<!-- Generated file — do not edit; regenerated with the SDK. -->

# Drafts — operations

Accessor: `client.drafts` · Source: `aidelly_ai/apis/drafts.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.drafts.create_draft

- **Route**: `POST /drafts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_draft(idempotency_key: str, body: DraftsRequest | DraftsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `DraftEnvelope`
- **Returns (raw)**: `ApiResult[DraftEnvelope, CreateDraftErrorBody]`
- **Error**: `CreateDraftErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DraftsRequest` | `aidelly_ai/models/drafts_request.py` |
| `DraftsRequestDict` | `aidelly_ai/models/drafts_request.py` |
| `DraftEnvelope` | `aidelly_ai/models/draft_envelope.py` |
| `CreateDraftErrorBody` | `aidelly_ai/errors/create_draft_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.drafts.delete_draft

- **Route**: `DELETE /drafts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_draft(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericDeleteResponse`
- **Returns (raw)**: `ApiResult[GenericDeleteResponse, DeleteDraftErrorBody]`
- **Error**: `DeleteDraftErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericDeleteResponse` | `aidelly_ai/models/generic_delete_response.py` |
| `DeleteDraftErrorBody` | `aidelly_ai/errors/delete_draft_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.drafts.get_draft

- **Route**: `GET /drafts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_draft(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `DraftEnvelope`
- **Returns (raw)**: `ApiResult[DraftEnvelope, GetDraftErrorBody]`
- **Error**: `GetDraftErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DraftEnvelope` | `aidelly_ai/models/draft_envelope.py` |
| `GetDraftErrorBody` | `aidelly_ai/errors/get_draft_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.drafts.list_drafts

- **Route**: `GET /drafts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_drafts(*, platform: str | None = None, limit: int | None = 25, offset: int | None = 0, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `platform` — query · `limit` — query · `offset` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `DraftListEnvelope`
- **Returns (raw)**: `ApiResult[DraftListEnvelope, ListDraftsErrorBody]`
- **Error**: `ListDraftsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DraftListEnvelope` | `aidelly_ai/models/draft_list_envelope.py` |
| `ListDraftsErrorBody` | `aidelly_ai/errors/list_drafts_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.drafts.update_draft

- **Route**: `PATCH /drafts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_draft(id_: UUID, idempotency_key: str, body: DraftsRequestUpdateDraft | DraftsRequestUpdateDraftDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `DraftEnvelope`
- **Returns (raw)**: `ApiResult[DraftEnvelope, UpdateDraftErrorBody]`
- **Error**: `UpdateDraftErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DraftsRequestUpdateDraft` | `aidelly_ai/models/drafts_request_update_draft.py` |
| `DraftsRequestUpdateDraftDict` | `aidelly_ai/models/drafts_request_update_draft.py` |
| `DraftEnvelope` | `aidelly_ai/models/draft_envelope.py` |
| `UpdateDraftErrorBody` | `aidelly_ai/errors/update_draft_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

