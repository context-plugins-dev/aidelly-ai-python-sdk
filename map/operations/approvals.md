<!-- Generated file — do not edit; regenerated with the SDK. -->

# Approvals — operations

Accessor: `client.approvals` · Source: `aidelly_ai/apis/approvals.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.approvals.action_approval_batch

- **Route**: `POST /approvals/{id}/action`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def action_approval_batch(id_: UUID, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ActionApprovalBatchErrorBody]`
- **Error**: `ActionApprovalBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ActionApprovalBatchErrorBody` | `aidelly_ai/errors/action_approval_batch_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.approvals.action_approval_items

- **Route**: `POST /approvals/items/action`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def action_approval_items(idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ActionApprovalItemsErrorBody]`
- **Error**: `ActionApprovalItemsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ActionApprovalItemsErrorBody` | `aidelly_ai/errors/action_approval_items_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.approvals.get_approval

- **Route**: `GET /approvals/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_approval(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetApprovalErrorBody]`
- **Error**: `GetApprovalErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetApprovalErrorBody` | `aidelly_ai/errors/get_approval_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.approvals.list_approvals

- **Route**: `GET /approvals`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_approvals(*, status: str | None = None, page: int | None = 1, limit: int | None = 10, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `page` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListApprovalsErrorBody]`
- **Error**: `ListApprovalsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListApprovalsErrorBody` | `aidelly_ai/errors/list_approvals_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

