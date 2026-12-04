<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ideas — operations

Accessor: `client.ideas` · Source: `aidelly_ai/apis/ideas.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ideas.create_idea

- **Route**: `POST /ideas`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_idea(idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, body: CreateIdeaRequest | CreateIdeaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `IdeaEnvelope`
- **Returns (raw)**: `ApiResult[IdeaEnvelope, CreateIdeaErrorBody]`
- **Error**: `CreateIdeaErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateIdeaRequest` | `aidelly_ai/models/create_idea_request.py` |
| `CreateIdeaRequestDict` | `aidelly_ai/models/create_idea_request.py` |
| `IdeaEnvelope` | `aidelly_ai/models/idea_envelope.py` |
| `CreateIdeaErrorBody` | `aidelly_ai/errors/create_idea_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.ideas.list_ideas

- **Route**: `GET /ideas`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_ideas(*, include_archived: bool | None = False, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_archived` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `IdeaListEnvelope`
- **Returns (raw)**: `ApiResult[IdeaListEnvelope, ListIdeasErrorBody]`
- **Error**: `ListIdeasErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdeaListEnvelope` | `aidelly_ai/models/idea_list_envelope.py` |
| `ListIdeasErrorBody` | `aidelly_ai/errors/list_ideas_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

