<!-- Generated file — do not edit; regenerated with the SDK. -->

# Photos — operations

Accessor: `client.photos` · Source: `aidelly_ai/apis/photos.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.photos.create_photo

- **Route**: `POST /photos`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_photo(idempotency_key: str, body: CreatePhotoRequest | CreatePhotoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `CreatePhotoResponse`
- **Returns (raw)**: `ApiResult[CreatePhotoResponse, CreatePhotoErrorBody]`
- **Error**: `CreatePhotoErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500, 502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreatePhotoRequest` | `aidelly_ai/models/create_photo_request.py` |
| `CreatePhotoRequestDict` | `aidelly_ai/models/create_photo_request.py` |
| `CreatePhotoResponse` | `aidelly_ai/models/create_photo_response.py` |
| `CreatePhotoErrorBody` | `aidelly_ai/errors/create_photo_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

