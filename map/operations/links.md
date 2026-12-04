<!-- Generated file — do not edit; regenerated with the SDK. -->

# Links — operations

Accessor: `client.links` · Source: `aidelly_ai/apis/links.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.links.create_short_link

- **Route**: `POST /links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_short_link(idempotency_key: str, body: LinksRequest | LinksRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `GenericResponse`
- **Returns (raw)**: `ApiResult[GenericResponse, CreateShortLinkErrorBody]`
- **Error**: `CreateShortLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LinksRequest` | `aidelly_ai/models/links_request.py` |
| `LinksRequestDict` | `aidelly_ai/models/links_request.py` |
| `GenericResponse` | `aidelly_ai/models/generic_response.py` |
| `CreateShortLinkErrorBody` | `aidelly_ai/errors/create_short_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.links.delete_short_link

- **Route**: `DELETE /links/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_short_link(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `LinksResponse`
- **Returns (raw)**: `ApiResult[LinksResponse, DeleteShortLinkErrorBody]`
- **Error**: `DeleteShortLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LinksResponse` | `aidelly_ai/models/links_response.py` |
| `DeleteShortLinkErrorBody` | `aidelly_ai/errors/delete_short_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.links.list_short_links

- **Route**: `GET /links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_short_links(*, active_only: bool | None = True, limit: int | None = 50, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `active_only` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericListResponse`
- **Returns (raw)**: `ApiResult[GenericListResponse, ListShortLinksErrorBody]`
- **Error**: `ListShortLinksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericListResponse` | `aidelly_ai/models/generic_list_response.py` |
| `ListShortLinksErrorBody` | `aidelly_ai/errors/list_short_links_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

