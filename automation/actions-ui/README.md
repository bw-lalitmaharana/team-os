# Actions UI

Local, zero-dependency editor for `product/meeting-transcripts/open-actions.md`.

```
python3 automation/actions-ui/server.py      # http://127.0.0.1:8765
```

## Actions tab
- Shows every table in the file (Lalit's items, backfill, cross-pod) as cards.
- Filter by status / track / stakeholder / raised date, search, one-click Done (stamps today's date) / 🔴 / 🟡 / Blocked / Not needed, full Edit, + Add.
- Only the edited row is rewritten; the markdown stays the source of truth. If the file changed on disk (e.g. `/meeting-debrief` ran), the save is refused with "reload".

## Inbox tab (Zoom poll)
An hourly cloud routine (`inbox-poll-prompt.md`) reads newly finished Zoom meetings and **proposes** ledger changes. It never edits `open-actions.md` and never touches Jira/Aha. Proposals land in two append-only files on `main`:

- `product/meeting-transcripts/inbox/proposals.md` — one row per proposal (`new` / `done` / `not-needed` / `update`), each with the quote it came from.
- `product/meeting-transcripts/inbox/processed.md` — every meeting already looked at, so nothing is re-read. Its Date column is the meeting's end time (UTC); the latest one is the **watermark** — each poll scans from the last synced meeting (minus an 8 h overlap), so it catches up after any downtime.

In the Inbox tab you **Accept** or **Dismiss** each one:

| Kind | Accept does |
|------|-------------|
| `new` | appends a row (`#max+1`, 🟡 Open (unverified), optional `**Track:**`) under *Inbox accepted (Zoom poll)*. A "possible duplicate" box shows if a similar row exists. |
| `done` | sets the target row to `✅ Done <today> (Zoom poll: …)` |
| `not-needed` | sets the target row to `⛔ Not needed <today> (Zoom poll: …)` |
| `update` | marks it reviewed — you edit the row yourself |

Dismissed / reviewed items can be restored.

- **Sync from GitHub** runs `git fetch origin main` and reads the inbox files via `git show origin/main:…` (cached in `automation/actions-ui/.cache/`, git-ignored). The UI also syncs automatically when you open the tab and the last sync is over 5 minutes old.
- Decisions are stored in `product/meeting-transcripts/inbox-decisions.json`. It sits next to the ledger — **commit it together with `open-actions.md`** after a triage session. The UI itself never runs git except the read-only fetch.
- Env vars: `INBOX_DIR=<path>` read the inbox files from a plain folder instead of git (tests); `INBOX_REF` (default `origin/main`); `INBOX_DECISIONS=<path>`.

## Misc
- Binds to 127.0.0.1 only. `ACTIONS_MD=<path>` and `PORT=<n>` override defaults.
- Commit the files yourself after editing; the UI does not write to git.
- Restart the server after pulling code changes (the HTML and the ledger are read per request, the Python is not).
