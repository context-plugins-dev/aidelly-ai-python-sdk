<!-- Generated file — do not edit; regenerated with the SDK. -->

# ViralTrends — operations

Accessor: `client.viral_trends` · Source: `aidelly_ai/apis/viral_trends.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.viral_trends.list_viral_trends

- **Route**: `GET /viral-trends`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_viral_trends(*, status: StatusAidellyPublicViralTrendsApiOrStr | None = None, limit: int | None = 60, offset: int | None = 0, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `limit` — query · `offset` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericListResponse`
- **Returns (raw)**: `ApiResult[GenericListResponse, ListViralTrendsErrorBody]`
- **Error**: `ListViralTrendsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusAidellyPublicViralTrendsApiOrStr` | `aidelly_ai/models/enums/status_aidelly_public_viral_trends_api.py` |
| `GenericListResponse` | `aidelly_ai/models/generic_list_response.py` |
| `ListViralTrendsErrorBody` | `aidelly_ai/errors/list_viral_trends_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

