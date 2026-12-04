<!-- Generated file — do not edit; regenerated with the SDK. -->

# Reports — operations

Accessor: `client.reports` · Source: `aidelly_ai/apis/reports.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reports.create_report

- **Route**: `POST /reports`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_report(idempotency_key: str, body: ReportsRequest | ReportsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `ReportsResponseWithDataAsDataReportsResponse`
- **Returns (raw)**: `ApiResult[ReportsResponseWithDataAsDataReportsResponse, CreateReportErrorBody]`
- **Error**: `CreateReportErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsRequest` | `aidelly_ai/models/reports_request.py` |
| `ReportsRequestDict` | `aidelly_ai/models/reports_request.py` |
| `ReportsResponseWithDataAsDataReportsResponse` | `aidelly_ai/models/reports_response_with_data_as_data_reports_response.py` |
| `CreateReportErrorBody` | `aidelly_ai/errors/create_report_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.reports.create_report_schedule

- **Route**: `POST /reports/schedules`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_report_schedule(idempotency_key: str, body: ReportsSchedulesRequest | ReportsSchedulesRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `ReportsSchedulesResponseCreateReportSchedule`
- **Returns (raw)**: `ApiResult[ReportsSchedulesResponseCreateReportSchedule, CreateReportScheduleErrorBody]`
- **Error**: `CreateReportScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsSchedulesRequest` | `aidelly_ai/models/reports_schedules_request.py` |
| `ReportsSchedulesRequestDict` | `aidelly_ai/models/reports_schedules_request.py` |
| `ReportsSchedulesResponseCreateReportSchedule` | `aidelly_ai/models/reports_schedules_response_create_report_schedule.py` |
| `CreateReportScheduleErrorBody` | `aidelly_ai/errors/create_report_schedule_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.reports.delete_report_schedule

- **Route**: `DELETE /reports/schedules/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_report_schedule(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ReportsSchedulesResponseDeleteReportSchedule`
- **Returns (raw)**: `ApiResult[ReportsSchedulesResponseDeleteReportSchedule, DeleteReportScheduleErrorBody]`
- **Error**: `DeleteReportScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsSchedulesResponseDeleteReportSchedule` | `aidelly_ai/models/reports_schedules_response_delete_report_schedule.py` |
| `DeleteReportScheduleErrorBody` | `aidelly_ai/errors/delete_report_schedule_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.reports.get_report

- **Route**: `GET /reports/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_report(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ReportsResponseWithDataAsDataReportsResponse`
- **Returns (raw)**: `ApiResult[ReportsResponseWithDataAsDataReportsResponse, GetReportErrorBody]`
- **Error**: `GetReportErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsResponseWithDataAsDataReportsResponse` | `aidelly_ai/models/reports_response_with_data_as_data_reports_response.py` |
| `GetReportErrorBody` | `aidelly_ai/errors/get_report_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.reports.get_report_schedule

- **Route**: `GET /reports/schedules/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_report_schedule(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ReportsSchedulesResponseGetReportSchedule`
- **Returns (raw)**: `ApiResult[ReportsSchedulesResponseGetReportSchedule, GetReportScheduleErrorBody]`
- **Error**: `GetReportScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsSchedulesResponseGetReportSchedule` | `aidelly_ai/models/reports_schedules_response_get_report_schedule.py` |
| `GetReportScheduleErrorBody` | `aidelly_ai/errors/get_report_schedule_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.reports.list_report_schedules

- **Route**: `GET /reports/schedules`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_report_schedules(*, limit: int | None = 50, offset: int | None = 0, active: bool | None = None, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query · `active` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ReportsSchedulesResponse`
- **Returns (raw)**: `ApiResult[ReportsSchedulesResponse, ListReportSchedulesErrorBody]`
- **Error**: `ListReportSchedulesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsSchedulesResponse` | `aidelly_ai/models/reports_schedules_response.py` |
| `ListReportSchedulesErrorBody` | `aidelly_ai/errors/list_report_schedules_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.reports.list_reports

- **Route**: `GET /reports`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_reports(*, limit: int | None = 50, offset: int | None = 0, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ReportsResponse`
- **Returns (raw)**: `ApiResult[ReportsResponse, ListReportsErrorBody]`
- **Error**: `ListReportsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsResponse` | `aidelly_ai/models/reports_response.py` |
| `ListReportsErrorBody` | `aidelly_ai/errors/list_reports_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.reports.update_report_schedule

- **Route**: `PUT /reports/schedules/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_report_schedule(id_: UUID, idempotency_key: str, body: ReportsSchedulesRequestUpdateReportSchedule | ReportsSchedulesRequestUpdateReportScheduleDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `ReportsSchedulesResponseUpdateReportSchedule`
- **Returns (raw)**: `ApiResult[ReportsSchedulesResponseUpdateReportSchedule, UpdateReportScheduleErrorBody]`
- **Error**: `UpdateReportScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportsSchedulesRequestUpdateReportSchedule` | `aidelly_ai/models/reports_schedules_request_update_report_schedule.py` |
| `ReportsSchedulesRequestUpdateReportScheduleDict` | `aidelly_ai/models/reports_schedules_request_update_report_schedule.py` |
| `ReportsSchedulesResponseUpdateReportSchedule` | `aidelly_ai/models/reports_schedules_response_update_report_schedule.py` |
| `UpdateReportScheduleErrorBody` | `aidelly_ai/errors/update_report_schedule_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

