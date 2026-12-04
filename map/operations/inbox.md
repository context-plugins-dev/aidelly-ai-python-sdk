<!-- Generated file — do not edit; regenerated with the SDK. -->

# Inbox — operations

Accessor: `client.inbox` · Source: `aidelly_ai/apis/inbox.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.inbox.create_inbox_automation

- **Route**: `POST /inbox/automations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_inbox_automation(idempotency_key: str, body: InboxAutomationsRequest | InboxAutomationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, CreateInboxAutomationErrorBody]`
- **Error**: `CreateInboxAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InboxAutomationsRequest` | `aidelly_ai/models/inbox_automations_request.py` |
| `InboxAutomationsRequestDict` | `aidelly_ai/models/inbox_automations_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `CreateInboxAutomationErrorBody` | `aidelly_ai/errors/create_inbox_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.delete_inbox_automation

- **Route**: `DELETE /inbox/automations/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_inbox_automation(id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, DeleteInboxAutomationErrorBody]`
- **Error**: `DeleteInboxAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `DeleteInboxAutomationErrorBody` | `aidelly_ai/errors/delete_inbox_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.draft_inbox_reply

- **Route**: `POST /inbox/items/{id}/ai-draft`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def draft_inbox_reply(id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, DraftInboxReplyErrorBody]`
- **Error**: `DraftInboxReplyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `DraftInboxReplyErrorBody` | `aidelly_ai/errors/draft_inbox_reply_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.get_inbox_lead

- **Route**: `GET /inbox/leads/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_inbox_lead(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetInboxLeadErrorBody]`
- **Error**: `GetInboxLeadErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetInboxLeadErrorBody` | `aidelly_ai/errors/get_inbox_lead_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.list_inbox_automations

- **Route**: `GET /inbox/automations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_inbox_automations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListInboxAutomationsErrorBody]`
- **Error**: `ListInboxAutomationsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListInboxAutomationsErrorBody` | `aidelly_ai/errors/list_inbox_automations_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.list_inbox_items

- **Route**: `GET /inbox/items`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_inbox_items(*, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cursor` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListInboxItemsErrorBody]`
- **Error**: `ListInboxItemsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListInboxItemsErrorBody` | `aidelly_ai/errors/list_inbox_items_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.list_inbox_leads

- **Route**: `GET /inbox/leads`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_inbox_leads(*, stage: StageOrStr | None = None, since: RFC3339DateTime | None = None, limit: int | None = None, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `stage` — query · `since` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListInboxLeadsErrorBody]`
- **Error**: `ListInboxLeadsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StageOrStr` | `aidelly_ai/models/enums/stage.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListInboxLeadsErrorBody` | `aidelly_ai/errors/list_inbox_leads_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.respond_inbox_item

- **Route**: `POST /inbox/items/{id}/respond`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def respond_inbox_item(id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, RespondInboxItemErrorBody]`
- **Error**: `RespondInboxItemErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `RespondInboxItemErrorBody` | `aidelly_ai/errors/respond_inbox_item_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.inbox.update_inbox_automation

- **Route**: `PATCH /inbox/automations/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_inbox_automation(id_: UUID, idempotency_key: str, body: InboxAutomationsRequestUpdateInboxAutomation | InboxAutomationsRequestUpdateInboxAutomationDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, UpdateInboxAutomationErrorBody]`
- **Error**: `UpdateInboxAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InboxAutomationsRequestUpdateInboxAutomation` | `aidelly_ai/models/inbox_automations_request_update_inbox_automation.py` |
| `InboxAutomationsRequestUpdateInboxAutomationDict` | `aidelly_ai/models/inbox_automations_request_update_inbox_automation.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `UpdateInboxAutomationErrorBody` | `aidelly_ai/errors/update_inbox_automation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

