<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConnectLinks — operations

Accessor: `client.connect_links` · Source: `aidelly_ai/apis/connect_links.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connect_links.create_connect_link

- **Route**: `POST /connect-links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_connect_link(idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, body: ConnectLinksRequest | ConnectLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `GenericResponse`
- **Returns (raw)**: `ApiResult[GenericResponse, CreateConnectLinkErrorBody]`
- **Error**: `CreateConnectLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectLinksRequest` | `aidelly_ai/models/connect_links_request.py` |
| `ConnectLinksRequestDict` | `aidelly_ai/models/connect_links_request.py` |
| `GenericResponse` | `aidelly_ai/models/generic_response.py` |
| `CreateConnectLinkErrorBody` | `aidelly_ai/errors/create_connect_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.connect_links.list_connect_link_connections

- **Route**: `GET /connect-links/{id}/connections`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_connect_link_connections(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericListResponse`
- **Returns (raw)**: `ApiResult[GenericListResponse, ListConnectLinkConnectionsErrorBody]`
- **Error**: `ListConnectLinkConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericListResponse` | `aidelly_ai/models/generic_list_response.py` |
| `ListConnectLinkConnectionsErrorBody` | `aidelly_ai/errors/list_connect_link_connections_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.connect_links.list_connect_links

- **Route**: `GET /connect-links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_connect_links(*, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericListResponse`
- **Returns (raw)**: `ApiResult[GenericListResponse, ListConnectLinksErrorBody]`
- **Error**: `ListConnectLinksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericListResponse` | `aidelly_ai/models/generic_list_response.py` |
| `ListConnectLinksErrorBody` | `aidelly_ai/errors/list_connect_links_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.connect_links.revoke_connect_link

- **Route**: `DELETE /connect-links/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def revoke_connect_link(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericResponse`
- **Returns (raw)**: `ApiResult[GenericResponse, RevokeConnectLinkErrorBody]`
- **Error**: `RevokeConnectLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericResponse` | `aidelly_ai/models/generic_response.py` |
| `RevokeConnectLinkErrorBody` | `aidelly_ai/errors/revoke_connect_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.connect_links.update_connect_link

- **Route**: `PATCH /connect-links/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_connect_link(id_: UUID, idempotency_key: str, body: ConnectLinksRequestUpdateConnectLink | ConnectLinksRequestUpdateConnectLinkDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `GenericResponse`
- **Returns (raw)**: `ApiResult[GenericResponse, UpdateConnectLinkErrorBody]`
- **Error**: `UpdateConnectLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectLinksRequestUpdateConnectLink` | `aidelly_ai/models/connect_links_request_update_connect_link.py` |
| `ConnectLinksRequestUpdateConnectLinkDict` | `aidelly_ai/models/connect_links_request_update_connect_link.py` |
| `GenericResponse` | `aidelly_ai/models/generic_response.py` |
| `UpdateConnectLinkErrorBody` | `aidelly_ai/errors/update_connect_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

