<!-- Generated file — do not edit; regenerated with the SDK. -->

# Calendar — operations

Accessor: `client.calendar` · Source: `aidelly_ai/apis/calendar.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.calendar.create_bulk_fill_job

- **Route**: `POST /calendar/bulk-fill`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_bulk_fill_job(idempotency_key: str, body: CalendarBulkFillRequest | CalendarBulkFillRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, CreateBulkFillJobErrorBody]`
- **Error**: `CreateBulkFillJobErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CalendarBulkFillRequest` | `aidelly_ai/models/calendar_bulk_fill_request.py` |
| `CalendarBulkFillRequestDict` | `aidelly_ai/models/calendar_bulk_fill_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `CreateBulkFillJobErrorBody` | `aidelly_ai/errors/create_bulk_fill_job_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.calendar.delete_calendar_event

- **Route**: `DELETE /calendar/events/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_calendar_event(id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, DeleteCalendarEventErrorBody]`
- **Error**: `DeleteCalendarEventErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `DeleteCalendarEventErrorBody` | `aidelly_ai/errors/delete_calendar_event_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.calendar.delete_calendar_share_link

- **Route**: `DELETE /calendar/share-links/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_calendar_share_link(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `CalendarShareLinksResponse`
- **Returns (raw)**: `ApiResult[CalendarShareLinksResponse, DeleteCalendarShareLinkErrorBody]`
- **Error**: `DeleteCalendarShareLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CalendarShareLinksResponse` | `aidelly_ai/models/calendar_share_links_response.py` |
| `DeleteCalendarShareLinkErrorBody` | `aidelly_ai/errors/delete_calendar_share_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.calendar.get_bulk_fill_job

- **Route**: `GET /calendar/bulk-fill/{jobId}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_bulk_fill_job(job_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetBulkFillJobErrorBody]`
- **Error**: `GetBulkFillJobErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetBulkFillJobErrorBody` | `aidelly_ai/errors/get_bulk_fill_job_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.calendar.list_calendar_events

- **Route**: `GET /calendar/events`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_calendar_events(*, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cursor` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListCalendarEventsErrorBody]`
- **Error**: `ListCalendarEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListCalendarEventsErrorBody` | `aidelly_ai/errors/list_calendar_events_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.calendar.update_calendar_event

- **Route**: `PATCH /calendar/events/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_calendar_event(id_: UUID, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, UpdateCalendarEventErrorBody]`
- **Error**: `UpdateCalendarEventErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `UpdateCalendarEventErrorBody` | `aidelly_ai/errors/update_calendar_event_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

