<!-- Generated file — do not edit; regenerated with the SDK. -->

# Queues — operations

Accessor: `client.queues` · Source: `aidelly_ai/apis/queues.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.queues.add_queue_items

- **Route**: `POST /queues/{id}/items`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def add_queue_items(id_: UUID, idempotency_key: str, body: QueuesItemsRequest | QueuesItemsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `QueuesItemsResponse`
- **Returns (raw)**: `ApiResult[QueuesItemsResponse, AddQueueItemsErrorBody]`
- **Error**: `AddQueueItemsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesItemsRequest` | `aidelly_ai/models/queues_items_request.py` |
| `QueuesItemsRequestDict` | `aidelly_ai/models/queues_items_request.py` |
| `QueuesItemsResponse` | `aidelly_ai/models/queues_items_response.py` |
| `AddQueueItemsErrorBody` | `aidelly_ai/errors/add_queue_items_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.queues.create_queue

- **Route**: `POST /queues`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_queue(idempotency_key: str, body: QueuesRequest | QueuesRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `QueuesResponseCreateQueue`
- **Returns (raw)**: `ApiResult[QueuesResponseCreateQueue, CreateQueueErrorBody]`
- **Error**: `CreateQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesRequest` | `aidelly_ai/models/queues_request.py` |
| `QueuesRequestDict` | `aidelly_ai/models/queues_request.py` |
| `QueuesResponseCreateQueue` | `aidelly_ai/models/queues_response_create_queue.py` |
| `CreateQueueErrorBody` | `aidelly_ai/errors/create_queue_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.queues.list_queues

- **Route**: `GET /queues`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_queues(*, limit: int | None = 20, offset: int | None = 0, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `QueuesResponse`
- **Returns (raw)**: `ApiResult[QueuesResponse, ListQueuesErrorBody]`
- **Error**: `ListQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesResponse` | `aidelly_ai/models/queues_response.py` |
| `ListQueuesErrorBody` | `aidelly_ai/errors/list_queues_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

