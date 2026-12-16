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
- Decisions are stored in `product/meeting-transcripts/inbox-decisions.json`. It sits next to the ledger — **commit it together with `open-actions.md`** after a triage session (the banner below gives you the command). The UI never commits or pushes; besides that fetch it only runs read-only `git status` / `rev-list`.

## Not-on-main banner
New Claude sessions and the cloud routines read the ledger from `origin/main`, so edits that sit only on your Mac are invisible to them. An amber banner under the header shows when `open-actions.md` or `inbox-decisions.json` has **uncommitted edits** or **commits not pushed** to `origin/main`, with a **Copy git command** button (`git add` those two files → `git commit` → `git pull --no-rebase` → `git push`; on another branch it pushes that branch and you merge it). You paste and run it yourself. A blue line shows when `main` has newer ledger commits than your checkout (pull, then ↻).

- Compared with your **last fetch** of `origin/main`: Inbox → Sync fetches, and your own `git push` updates it.
- Refreshes on load, after every save / Accept / Dismiss, after Sync, and when you switch back to the browser tab.
- Hidden when everything is on `main`, or when `ACTIONS_MD` points outside the repo.
- Counts commits by SHA, so commits on a branch (even pushed, or squash-merged) show as "not on main" until you switch to the updated `main`. On a detached HEAD it offers no command.
- Env vars: `INBOX_DIR=<path>` read the inbox files from a plain folder instead of git (tests); `INBOX_REF` (default `origin/main`); `INBOX_DECISIONS=<path>`.

## Misc
- Binds to 127.0.0.1 only. `ACTIONS_MD=<path>` and `PORT=<n>` override defaults.
- Commit the files yourself after editing (the banner's command does it); the UI does not write to git.
- Restart the server after pulling code changes (the HTML and the ledger are read per request, the Python is not).
