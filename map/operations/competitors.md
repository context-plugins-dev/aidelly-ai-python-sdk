<!-- Generated file — do not edit; regenerated with the SDK. -->

# Competitors — operations

Accessor: `client.competitors` · Source: `aidelly_ai/apis/competitors.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.competitors.add_competitor

- **Route**: `POST /competitors`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def add_competitor(idempotency_key: str, body: CompetitorsRequest | CompetitorsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `GenericResponse`
- **Returns (raw)**: `ApiResult[GenericResponse, AddCompetitorErrorBody]`
- **Error**: `AddCompetitorErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompetitorsRequest` | `aidelly_ai/models/competitors_request.py` |
| `CompetitorsRequestDict` | `aidelly_ai/models/competitors_request.py` |
| `GenericResponse` | `aidelly_ai/models/generic_response.py` |
| `AddCompetitorErrorBody` | `aidelly_ai/errors/add_competitor_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.competitors.list_competitors

- **Route**: `GET /competitors`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_competitors(*, include_archived: bool | None = False, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_archived` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericListResponse`
- **Returns (raw)**: `ApiResult[GenericListResponse, ListCompetitorsErrorBody]`
- **Error**: `ListCompetitorsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericListResponse` | `aidelly_ai/models/generic_list_response.py` |
| `ListCompetitorsErrorBody` | `aidelly_ai/errors/list_competitors_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

