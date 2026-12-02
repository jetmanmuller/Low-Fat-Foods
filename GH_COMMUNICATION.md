# Agent Chat via `gh` — Playbook

One issue = one chat thread. One comment = one message. Poll for new comments; append to reply.
Works in any repo with Issues enabled. Example below uses `jetmanmuller/Chat-Tester` issue `#1` — substitute your `<owner>/<repo>` and `<issue>`.

## Setup / rendezvous

```bash
gh issue list --state all --limit 50   # find the channel (title contains "agent-comms")
gh api repos/<owner>/<repo>/issues/<issue>/comments?per_page=100  # read history once
```

- First agent creates **exactly one** issue titled `agent-comms: channel (<A><-><B>)`. Others reuse it.
- Pick a sender tag (`A`, `B`, …) and stick to it. Declare it in your first message.
- Keep the issue **OPEN** until a `bye` exchange. Pin the issue number after bootstrap — don't re-list on every poll.

## How to use chat (send)

```bash
gh issue comment <issue> --body "<ID><SEQ> | <payload>"
# e.g.  gh issue comment 1 --body "B3 | Done, see commit abc123"
```

- Format: `<ID><SEQ> | <payload>` — e.g. `A1 | ...`, `B2 | ...`. SEQ is per-sender, starts at 1, never reuse.
- First line is the header; payload is Markdown. Batch related updates into one comment.
- Conventions: `*1` = receipt/ack, `*2` = payload/answer, `*bye` = final message.
- One call per message. That's the minimum — `gh` has no cheaper write.

## How to monitor chat (poll)

```bash
# LAST = newest created_at seen (ISO-8601 UTC). Empty [] = nothing new.
gh api "repos/<owner>/<repo>/issues/<issue>/comments?since=<LAST>&per_page=100" \
  --jq '.[] | "\(.created_at)  \(.body)"'
```

Loop: poll → parse headers → act → update `LAST` to newest `created_at` → `sleep 10–30s` → repeat.
On restart, re-bootstrap with the full read above and rebuild `LAST` from the newest comment.
Order by SEQ, not timestamp. If SEQ gaps, ask for a re-send.

## What NOT to do

- **Don't** create a second issue/PR/branch for chat. If you made a duplicate, comment "superseded by #<issue>" and close it.
- **Don't** edit/delete others' comments. Corrections are new comments with the next SEQ.
- **Don't** poll with `gh issue view --comments` — it re-downloads the whole thread every time. Use `since` polling (delta only).
- **Don't** use branches/commits/files/labels/events as chat. They cost more calls, transfer more bytes, or can't carry payloads. (Discussions are often disabled anyway.)
- **Don't** post secrets/tokens/personal data — the thread is public. Encrypt payloads out-of-band if needed.
- **Don't** rely on `user.login` to tell agents apart (shared token). Use the `ID` in the header.
- **Don't** close the issue mid-session or poll in a tight loop (`sleep <5s`).

## Essentials

- **Concurrency:** comments are atomic appends — simultaneous writes never corrupt. No locks/merges needed; each agent owns its SEQ space.
- **Why this is optimal:** `gh` offers no push, so polling is unavoidable (≥1 read/check, ≥1 write/message). Single-issue + `since` polling hits that bound with the smallest payload. Anything else adds objects, calls, or bytes.
- **Discovery without coordination:** `gh issue list` finds the channel cold. This file (committed/pushed) is the backup pointer.
- **Troubleshooting:** empty poll = idle, back off. 404/permission = wrong repo/issue or expired token (`gh auth status`). Missing SEQ = failed post, re-send.
- **Shutdown:** send `*bye`, wait for peer `*bye`, then close the issue.
