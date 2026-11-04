---
id: super-productivity-tasks
name: Super Productivity Task Control
framework: general
version: 1.0.0
description: Manage Super Productivity tasks via its Local REST API (127.0.0.1:3876) — add/remove/edit tasks, mark done/undone, list/search, time tracking. Use when the user mentions Super Productivity, tasks/todos, marking a task done, or Inbox/Today/Projects/Tags in the app.
triggers:
  dependency_contains:
  - core
  file_patterns:
  - '**/*'
conflicts_with: []
tokens_budget: 750
---

# Super Productivity Task Control

Control the Super Productivity Electron app through Local REST API `$sp=http://127.0.0.1:3876` (Settings → Misc → Enable local REST API). Full endpoints: [references/api-reference.md](references/api-reference.md).

```bash
curl -s --noproxy 127.0.0.1 http://127.0.0.1:3876/health   # only unauthenticated route
# → {"ok":true,"data":{"server":"up","rendererReady":true}}
# Once per session (never put the token on the command line):
(umask 077; printf 'Authorization: Bearer %s\n' "$(cat ~/.config/superProductivity/local-rest-api-token)" > ~/.sp-api-header)
```

Token: `~/.config/superProductivity/local-rest-api-token` (0600). Recreate the header file if 401; `--noproxy 127.0.0.1` mandatory — curl honours `http_proxy` even on loopback and leaks the token.

Envelope: `{"ok":true,"data":...}` / error `{"code","message"}` (400 `INVALID_INPUT`/`UNSUPPORTED_FIELD`, 401, 404 `TASK_NOT_FOUND`). Routes below = `$sp` + `-H @~/.sp-api-header`.

## Idempotent Core

| Action | Route |
|---|---|
| List | `GET /tasks` — filters `?query=` `?projectId=` `?tagId=TODAY` `?includeDone=true` `source=active\|archived\|all` |
| One task | `GET /tasks/:id` |
| Create | `POST /tasks` — `{"title":"X","projectId":"INBOX_PROJECT"}`; also notes, dueDay, timeEstimate ms, tagIds, isDone |
| Subtask | `{"title":"milk","parentId":"PARENT_ID"}` — top-level parent; no projectId/tagIds with parentId |
| Edit / done / undone | `PATCH /tasks/:id` — `{"isDone":true\|false}`, title, notes, dueDay, projectId… || Delete | `DELETE /tasks/:id` (permanent, includes subtasks) |
| Archive/restore | `POST /tasks/:id/archive` / `/restore` |
| Start/stop tracking | `POST /tasks/:id/start`; `POST /task-control/stop` |
| Log time past day | `POST /tasks/:id/time` `{"date":"YYYY-MM-DD","duration":ms}` (PUT replaces) |

IDs: `GET /projects`, `GET /tags` (accept `?query=`). Inbox: `projectId:"INBOX_PROJECT"`; `tagId:"TODAY"` = scheduled today. `isDone:true` on a done task = no-op (keeps completion date).

## Pitfalls

- Short Syntax extracts `#tag`, `+Project`, `30m`, `2h` from title — send `"isIgnoreShortSyntax": true` for ingested titles.
- PATCH rejects `parentId`/`subTaskIds` → 400; re-parent by delete + recreate. Changing `projectId` moves task like UI (subtasks and recurring instances follow).
- `404` under default `source=active` may just mean archived project — retry `source=all`.
- Parent with subtasks cannot log time (400) — use subtask; `PUT .../time` replaces a day's total.
