<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ecommerce — operations

Accessor: `client.ecommerce` · Source: `aidelly_ai/apis/ecommerce.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ecommerce.connect_ecommerce_store

- **Route**: `POST /ecommerce/stores`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def connect_ecommerce_store(idempotency_key: str, body: ConnectEcommerceStoreRequest | ConnectEcommerceStoreRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `EcommerceStoresResponseWithDataAsEcommerceStore`
- **Returns (raw)**: `ApiResult[EcommerceStoresResponseWithDataAsEcommerceStore, ConnectEcommerceStoreErrorBody]`
- **Error**: `ConnectEcommerceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectEcommerceStoreRequest` | `aidelly_ai/models/connect_ecommerce_store_request.py` |
| `ConnectEcommerceStoreRequestDict` | `aidelly_ai/models/connect_ecommerce_store_request.py` |
| `EcommerceStoresResponseWithDataAsEcommerceStore` | `aidelly_ai/models/ecommerce_stores_response_with_data_as_ecommerce_store.py` |
| `ConnectEcommerceStoreErrorBody` | `aidelly_ai/errors/connect_ecommerce_store_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.ecommerce.disconnect_ecommerce_store

- **Route**: `DELETE /ecommerce/stores/{id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def disconnect_ecommerce_store(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `EcommerceStoresResponseDisconnectEcommerceStore`
- **Returns (raw)**: `ApiResult[EcommerceStoresResponseDisconnectEcommerceStore, DisconnectEcommerceStoreErrorBody]`
- **Error**: `DisconnectEcommerceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcommerceStoresResponseDisconnectEcommerceStore` | `aidelly_ai/models/ecommerce_stores_response_disconnect_ecommerce_store.py` |
| `DisconnectEcommerceStoreErrorBody` | `aidelly_ai/errors/disconnect_ecommerce_store_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.ecommerce.get_ecommerce_store

- **Route**: `GET /ecommerce/stores/{id}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_ecommerce_store(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `EcommerceStoresResponseWithDataAsEcommerceStore`
- **Returns (raw)**: `ApiResult[EcommerceStoresResponseWithDataAsEcommerceStore, GetEcommerceStoreErrorBody]`
- **Error**: `GetEcommerceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcommerceStoresResponseWithDataAsEcommerceStore` | `aidelly_ai/models/ecommerce_stores_response_with_data_as_ecommerce_store.py` |
| `GetEcommerceStoreErrorBody` | `aidelly_ai/errors/get_ecommerce_store_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.ecommerce.list_ecommerce_products

- **Route**: `GET /ecommerce/products`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_ecommerce_products(*, store_id: UUID | None = None, q: str | None = None, limit: int | None = 50, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `store_id` — query · `q` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `EcommerceProductsResponse`
- **Returns (raw)**: `ApiResult[EcommerceProductsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EcommerceProductsResponse` | `aidelly_ai/models/ecommerce_products_response.py` |

### client.ecommerce.list_ecommerce_stores

- **Route**: `GET /ecommerce/stores`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_ecommerce_stores(*, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `EcommerceStoresResponse`
- **Returns (raw)**: `ApiResult[EcommerceStoresResponse, ListEcommerceStoresErrorBody]`
- **Error**: `ListEcommerceStoresErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcommerceStoresResponse` | `aidelly_ai/models/ecommerce_stores_response.py` |
| `ListEcommerceStoresErrorBody` | `aidelly_ai/errors/list_ecommerce_stores_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.ecommerce.sync_ecommerce_store

- **Route**: `POST /ecommerce/stores/{id}/sync`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def sync_ecommerce_store(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `EcommerceStoresSyncResponse`
- **Returns (raw)**: `ApiResult[EcommerceStoresSyncResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EcommerceStoresSyncResponse` | `aidelly_ai/models/ecommerce_stores_sync_response.py` |

