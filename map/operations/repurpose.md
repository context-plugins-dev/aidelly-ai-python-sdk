<!-- Generated file — do not edit; regenerated with the SDK. -->

# Repurpose — operations

Accessor: `client.repurpose` · Source: `aidelly_ai/apis/repurpose.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.repurpose.create_repurpose_job

- **Route**: `POST /repurpose/jobs`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_repurpose_job(idempotency_key: str, body: CreateRepurposeJobRequest | CreateRepurposeJobRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `RepurposeJobEnvelope`
- **Returns (raw)**: `ApiResult[RepurposeJobEnvelope, CreateRepurposeJobErrorBody]`
- **Error**: `CreateRepurposeJobErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 402, 403, 429, 500, 502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateRepurposeJobRequest` | `aidelly_ai/models/create_repurpose_job_request.py` |
| `CreateRepurposeJobRequestDict` | `aidelly_ai/models/create_repurpose_job_request.py` |
| `RepurposeJobEnvelope` | `aidelly_ai/models/repurpose_job_envelope.py` |
| `CreateRepurposeJobErrorBody` | `aidelly_ai/errors/create_repurpose_job_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.repurpose.get_repurpose_job

- **Route**: `GET /repurpose/jobs/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_repurpose_job(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `RepurposeJobEnvelope`
- **Returns (raw)**: `ApiResult[RepurposeJobEnvelope, GetRepurposeJobErrorBody]`
- **Error**: `GetRepurposeJobErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RepurposeJobEnvelope` | `aidelly_ai/models/repurpose_job_envelope.py` |
| `GetRepurposeJobErrorBody` | `aidelly_ai/errors/get_repurpose_job_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.repurpose.list_repurpose_jobs

- **Route**: `GET /repurpose/jobs`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_repurpose_jobs(*, limit: int | None = 20, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `RepurposeJobListEnvelope`
- **Returns (raw)**: `ApiResult[RepurposeJobListEnvelope, ListRepurposeJobsErrorBody]`
- **Error**: `ListRepurposeJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RepurposeJobListEnvelope` | `aidelly_ai/models/repurpose_job_list_envelope.py` |
| `ListRepurposeJobsErrorBody` | `aidelly_ai/errors/list_repurpose_jobs_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

