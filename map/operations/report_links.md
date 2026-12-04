<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReportLinks — operations

Accessor: `client.report_links` · Source: `aidelly_ai/apis/report_links.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.report_links.create_report_link

- **Route**: `POST /report-links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_report_link(idempotency_key: str, body: ReportLinksRequest | ReportLinksRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `ReportLinksResponseCreateReportLink`
- **Returns (raw)**: `ApiResult[ReportLinksResponseCreateReportLink, CreateReportLinkErrorBody]`
- **Error**: `CreateReportLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportLinksRequest` | `aidelly_ai/models/report_links_request.py` |
| `ReportLinksRequestDict` | `aidelly_ai/models/report_links_request.py` |
| `ReportLinksResponseCreateReportLink` | `aidelly_ai/models/report_links_response_create_report_link.py` |
| `CreateReportLinkErrorBody` | `aidelly_ai/errors/create_report_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.report_links.list_report_links

- **Route**: `GET /report-links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_report_links(*, mode: ModeAidellyPublicReportLinksApiOrStr | None = None, limit: int | None = 50, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `mode` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ReportLinksResponse`
- **Returns (raw)**: `ApiResult[ReportLinksResponse, ListReportLinksErrorBody]`
- **Error**: `ListReportLinksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeAidellyPublicReportLinksApiOrStr` | `aidelly_ai/models/enums/mode_aidelly_public_report_links_api.py` |
| `ReportLinksResponse` | `aidelly_ai/models/report_links_response.py` |
| `ListReportLinksErrorBody` | `aidelly_ai/errors/list_report_links_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.report_links.revoke_report_link

- **Route**: `DELETE /report-links/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def revoke_report_link(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ReportLinksResponseRevokeReportLink`
- **Returns (raw)**: `ApiResult[ReportLinksResponseRevokeReportLink, RevokeReportLinkErrorBody]`
- **Error**: `RevokeReportLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportLinksResponseRevokeReportLink` | `aidelly_ai/models/report_links_response_revoke_report_link.py` |
| `RevokeReportLinkErrorBody` | `aidelly_ai/errors/revoke_report_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

