# Super Productivity Local REST API — Full Reference

Source: app docs `docs/wiki/3.01-API.md` (verified 2026-11-04, app running on 127.0.0.1:3876).

- Base URL: `http://127.0.0.1:3876`, Bearer-token auth on everything except `GET /health`.
- Every response: `{"ok":true,"data":...}` or `{"ok":false,"error":{"code","message"}}`.
- Status codes: 200 success, 201 create, 400 `INVALID_INPUT`/`UNSUPPORTED_FIELD`, 401 `UNAUTHORIZED`, 404 not-found.

## Tasks

| Method | Path | Description |
|---|---|---|
| GET | `/tasks` | List tasks (filters below) |
| GET | `/tasks/:id` | Get task (`?include=issueUrl` opt-in) |
| POST | `/tasks` | Create task |
| PATCH | `/tasks/:id` | Update task |
| DELETE | `/tasks/:id` | Delete task |
| POST | `/tasks/:id/start` | Set as current task |
| POST | `/tasks/:id/time` | ADD time spent on a day |
| PUT | `/tasks/:id/time` | SET/replace a day's time (0 removes) |
| POST | `/tasks/:id/archive` | Archive |
| POST | `/tasks/:id/restore` | Restore archived |

**GET /tasks filters:** `query` (title contains, case-insensitive), `projectId`, `tagId` (`TODAY` = scheduled for today), `includeDone` (bool, default false), `source` (`active` | `archived` | `all`; default `active` excludes archived-project tasks).

**POST /tasks fields:** `title` (required, non-empty), `notes`, `isDone`, `timeEstimate` (ms), `timeSpent` (ms), `projectId`, `tagIds`, `dueDay` (`YYYY-MM-DD`), `dueWithTime`, `deadlineDay` (`YYYY-MM-DD` deadline), `deadlineWithTime` / `deadlineRemindAt` (ms Unix timestamps), `parentId` (subtask; parent must be top-level, else 404/400 `parent-is-subtask`), `isIgnoreShortSyntax` (bool, store title literally). `subTaskIds`/`projectId`+`tagIds` with `parentId` → 400 `UNSUPPORTED_FIELD`.

**Short Syntax:** title (or PATCH title) parsed per user settings: `#tag`, `+Project`, durations (`30m`, `2h`) extracted and applied. Ingested title from other apps should send `"isIgnoreShortSyntax": true`.

**PATCH rules:** accepts all POST fields plus `isDone:false` (undone). Not accepted: `parentId`, `subTaskIds` (`UNSUPPORTED_FIELD`) — no re-parenting via API. `plannedAt` deprecated alias of `dueWithTime` (`null` clears). `isDone:true` on done task: no-op, keeps completion date. Deadline fields mutually exclusive per type; clearing = explicit `null`s. Setting any deadline value re-applies automatic deadline-based Today planning (may rewrite `dueDay` without notice).

## Task Control

| Method | Path | Description |
|---|---|---|
| GET | `/status` | Current task + task count |
| GET | `/task-control/current` | Current task |
| POST | `/task-control/current` | Set current (`{"taskId": "x"}` or `null`) |
| POST | `/task-control/stop` | Stop current task |
| GET | `/focus` | Focus Mode state (read-only) |

## Time Logging

`POST/PUT /tasks/:id/time` body: `date` (`YYYY-MM-DD`, today or earlier, required), `duration` (ms, 0..24h; required). POST adds; PUT sets the day's total (0 = remove that day's entry). Rolls up to parent; a parent with subtasks → 400 (log on subtask); PATCH`timeSpent` is recalculated/overwritten — use these routes.

## Projects / Tags / Notes / Counters / Repeat

- `GET /projects?query=`, `GET /tags?query=`.
- Notes: `GET/POST /notes`, `GET/PATCH/DELETE /notes/:id`. Create needs `projectId` or `isPinnedToToday:true`. PATCH move (change `projectId`) must be alone in the request.
- Simple counters: `GET /simple-counters`, `PUT /simple-counters/:id/value {"value","date"?}` (ms for stopwatches), `POST /simple-counters/:id/increment {"by"?}` (never for stopwatches).
- Repeat configs: `GET /task-repeat-cfgs`, `GET /task-repeat-cfgs/:id`, `POST /task-repeat-cfgs {"taskId","quickSetting"?,...}` (`DAILY`, `MONDAY_TO_FRIDAY`, `WEEKLY_CURRENT_WEEKDAY`, `MONTHLY_*`, `YEARLY_CURRENT_DATE`, `CUSTOM` + `repeatCycle`/`repeatEvery`/weekday booleans), `PATCH /task-repeat-cfgs/:id` (schedule changes must include `quickSetting`; `isPaused` pause/resume), `DELETE /task-repeat-cfgs/:id` (stops repeating, keeps tasks).

## Alternative Surfaces for Agents

**Assistant MCP endpoint** — `http://127.0.0.1:3876/mcp` (Streamable HTTP stateless JSON). Shared listener, separate switch (Settings → Misc → Enable assistant access), separate access key (Bearer `<key>`; hash-only storage, refused when `Origin` header present — browsers can't reach it). Opt-in permissions, all off by default: Read tasks / Read task notes (8 KB cap via `get_task`) / Add new tasks to Inbox. Tools: `get_status` (always), `list_tasks`, `get_task`, `list_projects`, `list_tags` (read), `create_task` (write). MCP `create_task(title, notes?, dueDate?, dueTime?, repeat?)` supports **recurrence** unlike REST: `repeat` = `{"cycle","every"?,"weekdays"?}` with cycle daily|weekly|monthly|yearly, every 1–99, weekdays `"mon"`–`"sun"`. `create_task` reports `created` only after saved; on uncertain outcome it says so — retrying may duplicate.

**URL scheme actions** (Electron scheme `superproductivity://`): `://create-task?title=&notes=&projectId=` (max 300 chars title, notes 100k; Short Syntax NOT parsed, stored literally) and `://complete-task?title=` (case-insensitive exact preferred, else unique substring match; fails rather than guessing on ambiguity). Plus UI navigation actions (open add bar, Today, Inbox). Works while app off? No — app must run (cold launch OK).

## Agent Gap List (not reachable today)

| Missing | Workaround |
|---|---|
| Re-parenting a task | PATCH rejects `parentId` — delete + recreate under `parentId` |
| Creating recurring tasks via REST POST /tasks | Use MCP `create_task` with `repeat`, or create task first then `POST /task-repeat-cfgs` |
| Creating projects / tags | REST is read-only (`GET` only); only tasks/notes/counters created via API |
| Attachments, reminder settings, issue integration config | Not exposed |
| Export/backup, app settings | Not exposed (file-level only under `~/.config/superProductivity/`) |
| Notes in archive | `GET /tasks?source=archived` covers tasks only |

## Security Notes

- Token never on argv; keep it in a `0600` header/config file.
- Always `--noproxy 127.0.0.1` (avoid proxy leaking token).
- API does not authenticate itself: any local process binding 3876 while the app is off can harvest a token from the next client. Enable only on trusted single-user machines; regenerate the token if possibly exposed.
