<!-- Generated file — do not edit; regenerated with the SDK. -->

# Automations — operations

Accessor: `client.automations` · Source: `aidelly_ai/apis/automations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.automations.create_content_automation

- **Route**: `POST /content-automations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_content_automation(idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, CreateContentAutomationErrorBody]`
- **Error**: `CreateContentAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `CreateContentAutomationErrorBody` | `aidelly_ai/errors/create_content_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.automations.delete_content_automation

- **Route**: `DELETE /content-automations/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_content_automation(id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, DeleteContentAutomationErrorBody]`
- **Error**: `DeleteContentAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `DeleteContentAutomationErrorBody` | `aidelly_ai/errors/delete_content_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.automations.get_content_automation

- **Route**: `GET /content-automations/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_content_automation(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetContentAutomationErrorBody]`
- **Error**: `GetContentAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetContentAutomationErrorBody` | `aidelly_ai/errors/get_content_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.automations.list_content_automations

- **Route**: `GET /content-automations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_content_automations(*, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cursor` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListContentAutomationsErrorBody]`
- **Error**: `ListContentAutomationsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListContentAutomationsErrorBody` | `aidelly_ai/errors/list_content_automations_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.automations.trigger_content_automation

- **Route**: `POST /content-automations/{id}/trigger`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def trigger_content_automation(id_: UUID, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, TriggerContentAutomationErrorBody]`
- **Error**: `TriggerContentAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `TriggerContentAutomationErrorBody` | `aidelly_ai/errors/trigger_content_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.automations.update_content_automation

- **Route**: `PUT /content-automations/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_content_automation(id_: UUID, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, UpdateContentAutomationErrorBody]`
- **Error**: `UpdateContentAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `UpdateContentAutomationErrorBody` | `aidelly_ai/errors/update_content_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

