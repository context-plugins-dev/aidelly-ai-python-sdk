<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `aidelly_ai/apis/webhooks_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_api.create_webhook

- **Route**: `POST /webhooks`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_webhook(idempotency_key: str, body: CreateWebhookRequest | CreateWebhookRequestDict, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id` · `body` — JSON body
- **Returns (parsed)**: `WebhookEnvelope`
- **Returns (raw)**: `ApiResult[WebhookEnvelope, CreateWebhookErrorBody]`
- **Error**: `CreateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateWebhookRequest` | `aidelly_ai/models/create_webhook_request.py` |
| `CreateWebhookRequestDict` | `aidelly_ai/models/create_webhook_request.py` |
| `WebhookEnvelope` | `aidelly_ai/models/webhook_envelope.py` |
| `CreateWebhookErrorBody` | `aidelly_ai/errors/create_webhook_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.webhooks_api.delete_webhook

- **Route**: `DELETE /webhooks/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_webhook(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, DeleteWebhookErrorBody]`
- **Error**: `DeleteWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `DeleteWebhookErrorBody` | `aidelly_ai/errors/delete_webhook_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.webhooks_api.list_webhook_deliveries

- **Route**: `GET /webhooks/{id}/deliveries`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_webhook_deliveries(id_: UUID, *, status: StatusAidellyPublicWebhooksApiOrStr | None = None, limit: int | None = 25, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `status` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `WebhooksDeliveriesResponse`
- **Returns (raw)**: `ApiResult[WebhooksDeliveriesResponse, ListWebhookDeliveriesErrorBody]`
- **Error**: `ListWebhookDeliveriesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusAidellyPublicWebhooksApiOrStr` | `aidelly_ai/models/enums/status_aidelly_public_webhooks_api.py` |
| `WebhooksDeliveriesResponse` | `aidelly_ai/models/webhooks_deliveries_response.py` |
| `ListWebhookDeliveriesErrorBody` | `aidelly_ai/errors/list_webhook_deliveries_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.webhooks_api.list_webhooks

- **Route**: `GET /webhooks`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_webhooks(*, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListWebhooksErrorBody]`
- **Error**: `ListWebhooksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListWebhooksErrorBody` | `aidelly_ai/errors/list_webhooks_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

