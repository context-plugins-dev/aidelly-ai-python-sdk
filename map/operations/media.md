<!-- Generated file — do not edit; regenerated with the SDK. -->

# Media — operations

Accessor: `client.media` · Source: `aidelly_ai/apis/media.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.media.create_media_upload_url

- **Route**: `POST /media/upload-url`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_media_upload_url(idempotency_key: str, body: MediaUploadUrlRequest | MediaUploadUrlRequestDict, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id` · `body` — JSON body
- **Returns (parsed)**: `MediaUploadEnvelope`
- **Returns (raw)**: `ApiResult[MediaUploadEnvelope, CreateMediaUploadUrlErrorBody]`
- **Error**: `CreateMediaUploadUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MediaUploadUrlRequest` | `aidelly_ai/models/media_upload_url_request.py` |
| `MediaUploadUrlRequestDict` | `aidelly_ai/models/media_upload_url_request.py` |
| `MediaUploadEnvelope` | `aidelly_ai/models/media_upload_envelope.py` |
| `CreateMediaUploadUrlErrorBody` | `aidelly_ai/errors/create_media_upload_url_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.media.upload_media

- **Route**: `POST /media/upload`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def upload_media(idempotency_key: str, body: MediaDirectUploadRequest | MediaDirectUploadRequestDict, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id` · `body` — JSON body
- **Returns (parsed)**: `MediaDirectUploadEnvelope`
- **Returns (raw)**: `ApiResult[MediaDirectUploadEnvelope, UploadMediaErrorBody]`
- **Error**: `UploadMediaErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MediaDirectUploadRequest` | `aidelly_ai/models/media_direct_upload_request.py` |
| `MediaDirectUploadRequestDict` | `aidelly_ai/models/media_direct_upload_request.py` |
| `MediaDirectUploadEnvelope` | `aidelly_ai/models/media_direct_upload_envelope.py` |
| `UploadMediaErrorBody` | `aidelly_ai/errors/upload_media_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

