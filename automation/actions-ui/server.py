#!/usr/bin/env python3
"""Local UI for product/meeting-transcripts/open-actions.md. Stdlib only.

Run:  python3 automation/actions-ui/server.py   ->  http://127.0.0.1:8765
The markdown file stays the source of truth: the UI rewrites only the table rows you edit.
"""
import datetime, json, os, re, shlex, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inbox

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MD = os.environ.get("ACTIONS_MD", os.path.join(ROOT, "product/meeting-transcripts/open-actions.md"))
HTML = os.path.join(os.path.dirname(__file__), "index.html")
PORT = int(os.environ.get("PORT", 8765))
HERE = os.path.dirname(__file__)
DECISIONS = os.environ.get("INBOX_DECISIONS", os.path.join(os.path.dirname(MD), "inbox-decisions.json"))
LOCK = threading.Lock()  # one read-modify-write of the ledger or the decisions at a time
INBOX_SECTION = "Lalit's open items — Inbox accepted (Zoom poll)"


def load_json(name):
    try:
        with open(os.path.join(HERE, name), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return []


# Derived, read-only fields. The markdown stays the source of truth; edit people.json / tracks.json to tune them.
PEOPLE, TRACKS = load_json("people.json"), load_json("tracks.json")
ALIAS = {a: p["name"] for p in PEOPLE for a in p.get("aliases", [p["name"]])}
PEOPLE_RE = re.compile(r"(?<![\w])(" + "|".join(re.escape(a) for a in sorted(ALIAS, key=len, reverse=True)) + r")(?![\w])") if ALIAS else None
ISO_RE = re.compile(r"(?<![\d-])(20\d\d)-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])(?![\d-])")
MD_RE = re.compile(r"(?<![\d/.-])(1[0-2]|[1-9])/(3[01]|[12]\d|0?[1-9])(?![\d/])")
PREFIX_RE = re.compile(r"^((?:🔥|🟦)\s*)?\*\*([^*]+?):\*\*\s*")


def col(header, *pats):
    for p in pats:
        for i, h in enumerate(header):
            if re.search(p, h, re.I):
                return i
    return None


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_sep(line):
    s = line.strip().replace("|", "").replace(":", "").replace("-", "").strip()
    return line.strip().startswith("|") and s == ""


def read_lines():
    with open(MD, encoding="utf-8") as f:
        return f.read().split("\n")


def derive(header, cells, today=None):
    """raised date, stakeholders, track and display title for one row."""
    today = today or datetime.date.today()
    main = col(header, r"action", r"owe", r"dependency") or 0
    text = cells[main] if main < len(cells) else ""
    m = PREFIX_RE.match(text)
    prefix = m.group(2).strip() if m else ""
    title = (m.group(1) or "") + text[m.end():] if m else text
    # raised = earliest date in the From cell (cross-pod table: dates in the status, e.g. "Pending (7/20)")
    fi = col(header, r"\bfrom\b")
    src = cells[fi] if fi is not None and fi < len(cells) else ISO_RE.sub("", cells[-1] if cells else "")
    found = []
    for y, mo, d in ISO_RE.findall(src) if fi is not None else []:
        found.append(datetime.date(int(y), int(mo), int(d)))
    for mo, d in MD_RE.findall(src):
        try:
            c = datetime.date(today.year, int(mo), int(d))
        except ValueError:
            continue
        found.append(c if c <= today + datetime.timedelta(days=14) else c.replace(year=c.year - 1))
    # stakeholders: counterparties named in the action / dependency first, then who raised it
    order = [i for i in (col(header, r"action|dependency"), col(header, r"owe")) if i is not None]
    order += [i for i in (col(header, r"\bfrom\b"),) if i is not None]
    who = []
    for i in dict.fromkeys(order):
        for a in PEOPLE_RE.findall(cells[i]) if PEOPLE_RE and i < len(cells) else []:
            if ALIAS[a] not in who:
                who.append(ALIAS[a])
    # track: an exact track-name prefix wins, then rules on the prefix, then rules on the whole row
    track = next((t["name"] for t in TRACKS if t["name"].lower() == prefix.lower()), None)
    for blob in ([prefix] if prefix else []) + [" ".join(cells[:main + 1])]:
        for t in TRACKS:
            if track is None and re.search(t["match"], blob, re.I):
                track = t["name"]
    return {"raised": min(found).isoformat() if found else None, "people": who,
            "track": track or "Other", "title": title, "prefix": prefix}


def parse(lines):
    """Return tables: [{section, header, header_line, rows:[{line, cells}]}]"""
    tables, section, i = [], "", 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("#"):
            section = ln.lstrip("#").strip()
        if ln.strip().startswith("|") and i + 1 < len(lines) and is_sep(lines[i + 1]):
            hdr = split_row(ln)
            t = {"section": section, "header": hdr, "header_line": i, "header_raw": ln, "rows": [],
                 "kind": "wait" if col(hdr, r"owe") is not None else "mine",
                 "main": col(hdr, r"action", r"owe", r"dependency") or 0}
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                cells = split_row(lines[j])
                t["rows"].append({"line": j, "cells": cells, "raw": lines[j], **derive(hdr, cells)})
                j += 1
            tables.append(t)
            i = j
            continue
        i += 1
    return tables


def fmt(cells):
    return "| " + " | ".join(c.replace("|", "/").replace("\n", " ") for c in cells) + " |"


def save(lines):
    d = os.path.dirname(MD)
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    os.replace(tmp, MD)


# ---- Inbox: proposals from the hourly Zoom poll ----
class Refuse(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code, self.msg = code, msg


def numbered_rows(tables):
    return [(t, r) for t in tables if t["header"] and t["header"][0] == "#" for r in t["rows"]]


def inbox_view():
    props = inbox.parse_proposals(inbox.read_source("proposals.md"))
    done = inbox.parse_processed(inbox.read_source("processed.md"))
    dec = inbox.load_decisions(DECISIONS)
    num = {r["cells"][0]: r for _, r in numbered_rows(parse(read_lines()))}
    open_rows = [r for r in num.values() if not re.search(r"✅|⛔", r["cells"][-1])]
    for p in props:
        p["decision"] = dec.get(p["id"])
        p["row"] = None
        if p["kind"] in ("done", "not-needed", "update"):
            r = num.get(re.sub(r"\D", "", p["target"]) if re.search(r"\d", p["target"]) else "")
            if r:
                p["row"] = {"num": r["cells"][0], "text": r["title"], "status": r["cells"][-1]}
        if p["kind"] == "new":
            best = max(((inbox.similar(p["proposal"], r["title"]), r) for r in open_rows), default=(0, None), key=lambda x: x[0])
            if best[0] >= 0.5:
                p["similar"] = {"num": best[1]["cells"][0], "text": best[1]["title"], "score": round(best[0], 2)}
    return {"proposals": props, "info": inbox.source_info(),
            "processed": {"total": len(done), "recent": sorted(done, key=lambda d: d["date"], reverse=True)[:8]},
            "has_data": inbox.read_source("proposals.md") is not None or bool(done)}


def _short(s, n=80):
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def accept_new(p, lines):
    tables = parse(lines)
    nums = [int(r["cells"][0]) for _, r in numbered_rows(tables) if r["cells"][0].isdigit()]
    n = max(nums, default=0) + 1
    track = next((t["name"] for t in TRACKS if t["name"].lower() == p["track"].strip().lower()), "")
    action = (f"**{track}:** " if track else "") + p["proposal"].strip()
    cells = [str(n), action, "Zoom poll: " + p["source"].strip(), p["deadline"].strip() or "—", "🟡 Open (unverified)"]
    t = next((t for t in tables if t["section"] == INBOX_SECTION and t["header"][:1] == ["#"]), None)
    if t:
        lines.insert((t["rows"][-1]["line"] if t["rows"] else t["header_line"] + 1) + 1, fmt(cells))
    else:
        at = next((i for i, ln in enumerate(lines) if re.match(r"##\s+(Cross-pod|Archived)", ln)), None)
        block = [f"## {INBOX_SECTION}", "",
                 "> Accepted from the hourly Zoom poll Inbox. Rows are **unverified** until you confirm them against the meeting.", "",
                 "| # | Action | From | Deadline | Status |", "|---|--------|------|----------|--------|", fmt(cells), ""]
        if at is None:
            lines.extend([""] + block if lines and lines[-1].strip() else block)
        else:
            lines[at:at] = block
    return f"Added as #{n}", {"row": str(n)}


def accept_status(p, lines):
    m = re.search(r"\d+", p["target"])
    hit = next(((t, r) for t, r in numbered_rows(parse(lines)) if m and r["cells"][0] == m.group()), None)
    if not hit:
        raise Refuse(422, f"Row {p['target'] or '?'} is not in open-actions.md (it may be on another branch). Dismiss it, or add it first.")
    _, r = hit
    if re.search(r"✅|⛔", r["cells"][-1]):
        return f"#{r['cells'][0]} was already closed — recorded the decision, row unchanged", {"row": r["cells"][0]}
    icon, word = ("✅", "Done") if p["kind"] == "done" else ("⛔", "Not needed")
    cells = list(r["cells"])
    cells[-1] = f"{icon} {word} {datetime.date.today().isoformat()} (Zoom poll: {_short(p['source'])})"
    lines[r["line"]] = fmt(cells)
    return f"#{r['cells'][0]} marked {word}", {"row": r["cells"][0]}


def decide(pid, action):
    with LOCK:
        props = {p["id"]: p for p in inbox.parse_proposals(inbox.read_source("proposals.md"))}
        dec = inbox.load_decisions(DECISIONS)
        if action == "restore":  # only dismissals / reviews are reversible; a ledger edit is undone in the UI itself
            if dec.get(pid, {}).get("decision") not in ("dismissed", "reviewed"):
                raise Refuse(409, "Only dismissed or reviewed items can be restored.")
            del dec[pid]
            inbox.save_decisions(DECISIONS, dec)
            return "Restored to pending", {}
        p = props.get(pid)
        if not p:
            raise Refuse(404, "That proposal is no longer in the Inbox — sync and retry.")
        if pid in dec:
            raise Refuse(409, f"Already {dec[pid].get('decision')}.")
        result, extra = "Dismissed", {}
        if action == "dismiss":
            rec = {"decision": "dismissed"}
        elif action == "reviewed":
            rec = {"decision": "reviewed"}
            result = "Marked reviewed"
        elif action == "accept":
            if p["kind"] in ("new", "done", "not-needed"):
                lines = read_lines()
                result, extra = (accept_new if p["kind"] == "new" else accept_status)(p, lines)
                save(lines)
                rec = {"decision": "accepted", **extra}
            else:
                rec = {"decision": "reviewed"}
                result = "Marked reviewed"
        else:
            raise Refuse(400, "Unknown action.")
        rec["at"] = datetime.datetime.now().isoformat(timespec="seconds")
        dec[pid] = rec
        inbox.save_decisions(DECISIONS, dec)
        return result, extra


def git_status():
    """Ledger edits not on INBOX_REF yet (origin/main: what new Claude sessions and the routines read).

    Read-only: runs status / rev-list / rev-parse and never fetches, commits or pushes. "On main" means as of
    the last fetch (Inbox -> Sync fetches; a push updates it too). Returns {available: False, reason} when the
    ledger is outside the repo or git is unavailable. `command` / `pull_command` are for the user to run.
    """
    root = os.path.realpath(inbox.ROOT)
    rels = []
    for p in (MD, DECISIONS):
        r = os.path.relpath(os.path.realpath(p), root)
        if r == os.pardir or r.startswith(os.pardir + os.sep):
            return {"available": False, "reason": f"{os.path.basename(p)} is outside {root}"}
        rels.append(r.replace(os.sep, "/"))

    def git(*args):  # no optional index locks, so a commit you run in the terminal never collides with this
        return inbox._git("--no-optional-locks", "-c", "core.quotepath=off", *args, timeout=15)

    def count(rng):
        r = git("rev-list", "--count", rng, "--", *rels)
        out = r.stdout.strip()
        return int(out) if r.returncode == 0 and out.isdigit() else None

    ref = inbox.REF
    try:
        st = git("status", "--porcelain", "--untracked-files=all", "--", *rels)
        if st.returncode:
            return {"available": False, "reason": (st.stderr.strip() or "git status failed")[:200]}
        branch = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        ahead, behind = count(f"{ref}..HEAD"), count(f"HEAD..{ref}")
    except (OSError, subprocess.SubprocessError) as e:
        return {"available": False, "reason": f"{type(e).__name__}: {e}"[:200]}

    changed = [{"path": ln[3:], "state": ln[:2].strip()} for ln in st.stdout.splitlines() if ln.strip()]
    remote, _, ref_branch = ref.partition("/")
    on_ref = branch == ref_branch
    q, cd = shlex.quote, f"cd {shlex.quote(inbox.ROOT)}"
    pull = f"git pull --no-rebase --no-edit {q(remote)} {q(ref_branch)}"  # routines push to main hourly: always pull first
    steps = []
    if branch not in ("HEAD", ""):  # detached HEAD: suggest nothing rather than a commit on no branch
        if changed:
            steps += ["git add " + " ".join(q(c["path"]) for c in changed),
                      "git commit -m " + q(f"open-actions: triage {datetime.date.today().isoformat()}")]
        if changed or ahead:
            steps += [pull, f"git push {q(remote)} {q(ref_branch)}"] if on_ref else [f"git push -u {q(remote)} {q(branch)}"]
    return {"available": True, "branch": branch, "ref": ref, "on_ref": on_ref, "changed": changed,
            "ahead": ahead, "behind": behind,
            "command": " && ".join([cd, *steps]) if steps else "",
            "pull_command": f"{cd} && {pull}" if on_ref else ""}


class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _json(self):
        return json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")

    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path == "/api/tables":
            return self._send(200, json.dumps(parse(read_lines())))
        if self.path == "/api/inbox":
            return self._send(200, json.dumps(inbox_view()))
        if self.path == "/api/git":
            return self._send(200, json.dumps(git_status()))
        if self.path == "/api/meta":
            return self._send(200, json.dumps({"tracks": TRACKS, "people": {p["name"]: p.get("role", "") for p in PEOPLE}}))
        if self.path in ("/", "/index.html"):
            with open(HTML, "rb") as f:
                return self._send(200, f.read(), "text/html")
        self._send(404, "{}")

    def do_PUT(self):  # edit a row; refuses if the file changed underneath
        b = self._json()
        with LOCK:
            lines = read_lines()
            n = b["line"]
            if n >= len(lines) or lines[n] != b["raw"]:
                return self._send(409, json.dumps({"error": "File changed on disk; reload."}))
            lines[n] = fmt(b["cells"])
            save(lines)
        self._send(200, json.dumps({"ok": True}))

    def do_POST(self):
        if self.path == "/api/inbox/sync":
            return self._send(200, json.dumps(inbox.sync()))
        if self.path == "/api/inbox/decide":
            b = self._json()
            try:
                msg, extra = decide(str(b.get("id", "")), str(b.get("action", "")))
            except Refuse as e:
                return self._send(e.code, json.dumps({"error": e.msg}))
            return self._send(200, json.dumps({"ok": True, "message": msg, **extra}))
        b = self._json()  # append a row to a table
        with LOCK:
            lines = read_lines()
            tables = parse(lines)
            t = next((t for t in tables if t["header_line"] == b["header_line"]), None)
            if not t or lines[t["header_line"]].strip() != b["header_raw"].strip():
                return self._send(409, json.dumps({"error": "File changed on disk; reload."}))
            at = (t["rows"][-1]["line"] if t["rows"] else t["header_line"] + 1) + 1
            lines.insert(at, fmt(b["cells"]))
            save(lines)
        self._send(200, json.dumps({"ok": True}))


if __name__ == "__main__":
    if not os.path.exists(MD):
        sys.exit(f"Not found: {MD}")
    print(f"Editing {MD}\nInbox: {inbox.INBOX_DIR or inbox.REF}  decisions: {DECISIONS}\nhttp://127.0.0.1:{PORT}  (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
