<!-- Generated file — do not edit; regenerated with the SDK. -->

# Bio — operations

Accessor: `client.bio` · Source: `aidelly_ai/apis/bio.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.bio.get_bio_page

- **Route**: `GET /bio`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_bio_page(*, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericResponse`
- **Returns (raw)**: `ApiResult[GenericResponse, GetBioPageErrorBody]`
- **Error**: `GetBioPageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericResponse` | `aidelly_ai/models/generic_response.py` |
| `GetBioPageErrorBody` | `aidelly_ai/errors/get_bio_page_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

