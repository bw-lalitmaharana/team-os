"""Inbox support for the Actions UI: proposals written by the hourly Zoom-poll routine.

The routine (a cloud scheduled task, see inbox-poll-prompt.md) only ever APPENDS to two files on `main`:
  product/meeting-transcripts/inbox/proposals.md   one row per suggested change to open-actions.md
  product/meeting-transcripts/inbox/processed.md   one row per Zoom meeting already read (so it is never re-read);
                                                    its Date is the meeting END time (UTC) = the poll's watermark
It never edits open-actions.md. Nothing reaches the ledger until you click Accept in the UI.

Your decisions live in product/meeting-transcripts/inbox-decisions.json (next to the ledger, local to your branch),
never in the routine's files, so a routine push can never conflict with them.

Source of the proposals:
  INBOX_DIR=<dir>   read proposals.md / processed.md straight from a directory (tests, offline)
  otherwise         `git fetch origin main`, then `git show origin/main:<file>` into automation/actions-ui/.cache/
                    (your checkout is usually on a feature branch while routines push main, so the working tree
                    is the wrong place to look). INBOX_REF overrides the ref (default origin/main).
"""
import json, os, re, subprocess, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
REL = "product/meeting-transcripts/inbox"
FILES = ("proposals.md", "processed.md")
CACHE = os.path.join(HERE, ".cache")
REF = os.environ.get("INBOX_REF", "origin/main")
INBOX_DIR = os.environ.get("INBOX_DIR") or None
KINDS = ("new", "done", "not-needed", "update")

if not re.fullmatch(r"[\w][\w./-]*", REF):
    raise SystemExit(f"Bad INBOX_REF: {REF!r}")


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _is_sep(line):
    s = line.strip()
    return s.startswith("|") and not s.replace("|", "").replace(":", "").replace("-", "").strip()


def _table(text, need):
    """Rows of the first table whose header names include all of `need` (case-insensitive) -> list of dicts."""
    lines = (text or "").split("\n")
    for i, ln in enumerate(lines):
        if not (ln.strip().startswith("|") and i + 1 < len(lines) and _is_sep(lines[i + 1])):
            continue
        head = [h.lower() for h in _cells(ln)]
        if not all(n in head for n in need):
            continue
        out, j = [], i + 2
        while j < len(lines) and lines[j].strip().startswith("|"):
            c = _cells(lines[j])
            out.append({h: (c[k] if k < len(c) else "") for k, h in enumerate(head)})
            j += 1
        return out
    return []


def parse_proposals(text):
    """-> [{id, kind, target, proposal, track, deadline, source, evidence, proposed}] (first row wins per id)."""
    seen, out = set(), []
    for r in _table(text, ["id", "kind", "proposal"]):
        pid = r.get("id", "").strip()
        if not pid or pid in seen:
            continue
        seen.add(pid)
        kind = r.get("kind", "").strip().lower().replace(" ", "-").replace("_", "-")
        out.append({"id": pid, "kind": kind if kind in KINDS else "update", "raw_kind": kind,
                    "target": r.get("target", ""), "proposal": r.get("proposal", ""), "track": r.get("track", ""),
                    "deadline": r.get("deadline", ""), "source": r.get("source", ""),
                    "evidence": r.get("evidence/quote", r.get("evidence", "")), "proposed": r.get("proposed", "")})
    return out


def parse_processed(text):
    return [{"uuid": r.get("uuid", ""), "date": r.get("date", ""), "topic": r.get("topic", ""), "result": r.get("result", "")}
            for r in _table(text, ["uuid", "result"]) if r.get("uuid")]


# ---- source of the files ----
def read_source(name):
    """Text of an inbox file, or None when it has not been synced / does not exist yet."""
    path = os.path.join(INBOX_DIR or CACHE, name)
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return None


def _meta_path():
    return os.path.join(CACHE, "meta.json")


def source_info():
    if INBOX_DIR:
        return {"source": "dir", "where": INBOX_DIR, "synced_at": None, "head": None}
    try:
        with open(_meta_path(), encoding="utf-8") as f:
            m = json.load(f)
    except (OSError, ValueError):
        m = {}
    return {"source": "git", "where": REF, "synced_at": m.get("synced_at"), "head": m.get("head"), "note": m.get("note")}


def _git(*args, timeout=60):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True, timeout=timeout)


def sync():
    """git fetch the remote branch and cache the two inbox files from REF. Returns {ok, ...}; never raises."""
    if INBOX_DIR:
        return {"ok": True, "source": "dir", "note": "INBOX_DIR is set; nothing to fetch."}
    remote, _, branch = REF.partition("/")
    try:
        f = _git("fetch", "--quiet", remote, branch)
        if f.returncode:
            return {"ok": False, "error": "git fetch failed: " + (f.stderr.strip() or f.stdout.strip())[:300]}
        head = _git("rev-parse", "--short", REF).stdout.strip()
        os.makedirs(CACHE, exist_ok=True)
        missing = []
        for name in FILES:
            r = _git("show", f"{REF}:{REL}/{name}")
            dest = os.path.join(CACHE, name)
            if r.returncode:
                missing.append(name)  # the routine has not written it yet: that is normal on day one
                if os.path.exists(dest):
                    os.remove(dest)
                continue
            _atomic(dest, r.stdout)
        note = f"{', '.join(missing)} not on {REF} yet (the routine has not run)" if missing else None
        meta = {"synced_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "head": head, "note": note}
        _atomic(_meta_path(), json.dumps(meta))
        return {"ok": True, **meta}
    except (OSError, subprocess.SubprocessError) as e:
        return {"ok": False, "error": f"{type(e).__name__}: {e}"[:300]}


def _atomic(path, text):
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


# ---- your decisions ----
def load_decisions(path):
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def save_decisions(path, d):
    _atomic(path, json.dumps(d, indent=1, sort_keys=True, ensure_ascii=False) + "\n")


_WORD = re.compile(r"[a-z0-9]{3,}")


def similar(a, b):
    """Jaccard overlap of the word sets, used only to warn about a possible duplicate row."""
    x, y = set(_WORD.findall(a.lower())), set(_WORD.findall(b.lower()))
    return len(x & y) / len(x | y) if x and y else 0.0
