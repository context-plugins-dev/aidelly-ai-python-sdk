<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tasks — operations

Accessor: `client.tasks` · Source: `aidelly_ai/apis/tasks.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tasks.create_task

- **Route**: `POST /tasks`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_task(idempotency_key: str, body: TasksRequest | TasksRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `TaskEnvelope`
- **Returns (raw)**: `ApiResult[TaskEnvelope, CreateTaskErrorBody]`
- **Error**: `CreateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TasksRequest` | `aidelly_ai/models/tasks_request.py` |
| `TasksRequestDict` | `aidelly_ai/models/tasks_request.py` |
| `TaskEnvelope` | `aidelly_ai/models/task_envelope.py` |
| `CreateTaskErrorBody` | `aidelly_ai/errors/create_task_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.tasks.delete_task

- **Route**: `DELETE /tasks/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_task(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `TasksResponse`
- **Returns (raw)**: `ApiResult[TasksResponse, DeleteTaskErrorBody]`
- **Error**: `DeleteTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TasksResponse` | `aidelly_ai/models/tasks_response.py` |
| `DeleteTaskErrorBody` | `aidelly_ai/errors/delete_task_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.tasks.get_task

- **Route**: `GET /tasks/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_task(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `TaskEnvelope`
- **Returns (raw)**: `ApiResult[TaskEnvelope, GetTaskErrorBody]`
- **Error**: `GetTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskEnvelope` | `aidelly_ai/models/task_envelope.py` |
| `GetTaskErrorBody` | `aidelly_ai/errors/get_task_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.tasks.list_tasks

- **Route**: `GET /tasks`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_tasks(*, status: str | None = None, assignee: UUID | None = None, mine: bool | None = False, include_completed: bool | None = False, limit: int | None = 50, offset: int | None = 0, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `assignee` — query · `mine` — query · `include_completed` — query · `limit` — query · `offset` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `TaskListEnvelope`
- **Returns (raw)**: `ApiResult[TaskListEnvelope, ListTasksErrorBody]`
- **Error**: `ListTasksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskListEnvelope` | `aidelly_ai/models/task_list_envelope.py` |
| `ListTasksErrorBody` | `aidelly_ai/errors/list_tasks_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.tasks.update_task

- **Route**: `PATCH /tasks/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_task(id_: UUID, idempotency_key: str, body: TasksRequestUpdateTask | TasksRequestUpdateTaskDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `TaskEnvelope`
- **Returns (raw)**: `ApiResult[TaskEnvelope, UpdateTaskErrorBody]`
- **Error**: `UpdateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TasksRequestUpdateTask` | `aidelly_ai/models/tasks_request_update_task.py` |
| `TasksRequestUpdateTaskDict` | `aidelly_ai/models/tasks_request_update_task.py` |
| `TaskEnvelope` | `aidelly_ai/models/task_envelope.py` |
| `UpdateTaskErrorBody` | `aidelly_ai/errors/update_task_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

