<!-- Generated file — do not edit; regenerated with the SDK. -->

# Brand — operations

Accessor: `client.brand` · Source: `aidelly_ai/apis/brand.py` · 16 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.brand.add_brain_document

- **Route**: `POST /brain/documents`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def add_brain_document(idempotency_key: str, body: BrainDocumentsRequest | BrainDocumentsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, AddBrainDocumentErrorBody]`
- **Error**: `AddBrainDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 500] · `RawError` [409, 413, 415, 422, 429, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `BrainDocumentsRequest` | `aidelly_ai/models/brain_documents_request.py` |
| `BrainDocumentsRequestDict` | `aidelly_ai/models/brain_documents_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `AddBrainDocumentErrorBody` | `aidelly_ai/errors/add_brain_document_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.add_brain_entry

- **Route**: `POST /brain/entries`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def add_brain_entry(idempotency_key: str, body: BrainEntriesRequest | BrainEntriesRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, AddBrainEntryErrorBody]`
- **Error**: `AddBrainEntryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [409, 422, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `BrainEntriesRequest` | `aidelly_ai/models/brain_entries_request.py` |
| `BrainEntriesRequestDict` | `aidelly_ai/models/brain_entries_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `AddBrainEntryErrorBody` | `aidelly_ai/errors/add_brain_entry_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.archive_brain_entry

- **Route**: `POST /brain/entries/{id}/archive`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def archive_brain_entry(id_: UUID, idempotency_key: str, body: BrainEntriesArchiveRequest | BrainEntriesArchiveRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ArchiveBrainEntryErrorBody]`
- **Error**: `ArchiveBrainEntryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [409, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `BrainEntriesArchiveRequest` | `aidelly_ai/models/brain_entries_archive_request.py` |
| `BrainEntriesArchiveRequestDict` | `aidelly_ai/models/brain_entries_archive_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ArchiveBrainEntryErrorBody` | `aidelly_ai/errors/archive_brain_entry_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.complete_brain_document_upload

- **Route**: `POST /brain/documents/{upload_id}/complete`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def complete_brain_document_upload(upload_id: str, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, body: BrainDocumentsCompleteRequest | BrainDocumentsCompleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `upload_id`, `idempotency_key`
- **Params**: `upload_id` — path · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, CompleteBrainDocumentUploadErrorBody]`
- **Error**: `CompleteBrainDocumentUploadErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 500] · `RawError` [404, 409, 410, 413, 429, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `BrainDocumentsCompleteRequest` | `aidelly_ai/models/brain_documents_complete_request.py` |
| `BrainDocumentsCompleteRequestDict` | `aidelly_ai/models/brain_documents_complete_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `CompleteBrainDocumentUploadErrorBody` | `aidelly_ai/errors/complete_brain_document_upload_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.create_brain_document_upload_url

- **Route**: `POST /brain/documents/upload-url`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_brain_document_upload_url(idempotency_key: str, body: BrainDocumentsUploadUrlRequest | BrainDocumentsUploadUrlRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, CreateBrainDocumentUploadUrlErrorBody]`
- **Error**: `CreateBrainDocumentUploadUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 500] · `RawError` [409, 413, 429, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `BrainDocumentsUploadUrlRequest` | `aidelly_ai/models/brain_documents_upload_url_request.py` |
| `BrainDocumentsUploadUrlRequestDict` | `aidelly_ai/models/brain_documents_upload_url_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `CreateBrainDocumentUploadUrlErrorBody` | `aidelly_ai/errors/create_brain_document_upload_url_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.delete_brain_document

- **Route**: `DELETE /brain/documents/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_brain_document(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, DeleteBrainDocumentErrorBody]`
- **Error**: `DeleteBrainDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [409, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `DeleteBrainDocumentErrorBody` | `aidelly_ai/errors/delete_brain_document_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.get_brain_context

- **Route**: `GET /brain/context`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_brain_context(*, topic: str | None = None, platform: str | None = None, purpose: PurposeOrStr | None = Purpose.MCP, token_budget: int | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `topic` — query · `platform` — query · `purpose` — query · `token_budget` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetBrainContextErrorBody]`
- **Error**: `GetBrainContextErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PurposeOrStr` | `aidelly_ai/models/enums/purpose.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetBrainContextErrorBody` | `aidelly_ai/errors/get_brain_context_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.get_brain_document

- **Route**: `GET /brain/documents/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_brain_document(id_: UUID, *, offset: int | None = 0, max_chars: int | None = 8000, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `offset` — query · `max_chars` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetBrainDocumentErrorBody]`
- **Error**: `GetBrainDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetBrainDocumentErrorBody` | `aidelly_ai/errors/get_brain_document_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.get_brain_entry

- **Route**: `GET /brain/entries/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_brain_entry(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetBrainEntryErrorBody]`
- **Error**: `GetBrainEntryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetBrainEntryErrorBody` | `aidelly_ai/errors/get_brain_entry_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.get_brand_profile

- **Route**: `GET /brand/profile`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_brand_profile(*, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `BrandProfileResponseWithSuccess`
- **Returns (raw)**: `ApiResult[BrandProfileResponseWithSuccess, GetBrandProfileErrorBody]`
- **Error**: `GetBrandProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrandProfileResponseWithSuccess` | `aidelly_ai/models/brand_profile_response_with_success.py` |
| `GetBrandProfileErrorBody` | `aidelly_ai/errors/get_brand_profile_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.get_brand_settings_context

- **Route**: `GET /brand/settings-context`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_brand_settings_context(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetBrandSettingsContextErrorBody]`
- **Error**: `GetBrandSettingsContextErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetBrandSettingsContextErrorBody` | `aidelly_ai/errors/get_brand_settings_context_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.list_brain_documents

- **Route**: `GET /brain/documents`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_brain_documents(*, document_type: DocumentTypeOrStr | None = None, status: StatusListBrainDocumentsOrStr | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `document_type` — query · `status` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListBrainDocumentsErrorBody]`
- **Error**: `ListBrainDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DocumentTypeOrStr` | `aidelly_ai/models/enums/document_type.py` |
| `StatusListBrainDocumentsOrStr` | `aidelly_ai/models/enums/status_list_brain_documents.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListBrainDocumentsErrorBody` | `aidelly_ai/errors/list_brain_documents_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.list_brain_entries

- **Route**: `GET /brain/entries`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_brain_entries(*, scope: ScopeListBrainEntriesOrStr | None = ScopeListBrainEntries.WORKSPACE, status: StatusOrStr | None = Status.ACTIVE, types: str | None = None, q: str | None = None, cursor: str | None = None, limit: int | None = 20, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `scope` — query · `status` — query · `types` — query · `q` — query · `cursor` — query · `limit` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListBrainEntriesErrorBody]`
- **Error**: `ListBrainEntriesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScopeListBrainEntriesOrStr` | `aidelly_ai/models/enums/scope_list_brain_entries.py` |
| `StatusOrStr` | `aidelly_ai/models/enums/status.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListBrainEntriesErrorBody` | `aidelly_ai/errors/list_brain_entries_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.search_brain

- **Route**: `GET /brain/search`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def search_brain(*, q: str | None = "", scope: ScopeOrStr | None = Scope.ALL, types: str | None = None, limit: int | None = 20, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `q` — query · `scope` — query · `types` — query · `limit` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, SearchBrainErrorBody]`
- **Error**: `SearchBrainErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScopeOrStr` | `aidelly_ai/models/enums/scope.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `SearchBrainErrorBody` | `aidelly_ai/errors/search_brain_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.update_brain_entry

- **Route**: `PATCH /brain/entries/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_brain_entry(id_: UUID, idempotency_key: str, body: BrainEntriesRequestUpdateBrainEntry | BrainEntriesRequestUpdateBrainEntryDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, UpdateBrainEntryErrorBody]`
- **Error**: `UpdateBrainEntryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [409, 422, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `BrainEntriesRequestUpdateBrainEntry` | `aidelly_ai/models/brain_entries_request_update_brain_entry.py` |
| `BrainEntriesRequestUpdateBrainEntryDict` | `aidelly_ai/models/brain_entries_request_update_brain_entry.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `UpdateBrainEntryErrorBody` | `aidelly_ai/errors/update_brain_entry_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.brand.update_brand_profile

- **Route**: `PUT /brand/profile`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_brand_profile(idempotency_key: str, body: BrandProfileRequest | BrandProfileRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `BrandProfileResponseWithSuccess`
- **Returns (raw)**: `ApiResult[BrandProfileResponseWithSuccess, UpdateBrandProfileErrorBody]`
- **Error**: `UpdateBrandProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrandProfileRequest` | `aidelly_ai/models/brand_profile_request.py` |
| `BrandProfileRequestDict` | `aidelly_ai/models/brand_profile_request.py` |
| `BrandProfileResponseWithSuccess` | `aidelly_ai/models/brand_profile_response_with_success.py` |
| `UpdateBrandProfileErrorBody` | `aidelly_ai/errors/update_brand_profile_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

