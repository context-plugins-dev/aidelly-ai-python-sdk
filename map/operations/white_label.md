<!-- Generated file — do not edit; regenerated with the SDK. -->

# WhiteLabel — operations

Accessor: `client.white_label` · Source: `aidelly_ai/apis/white_label.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.white_label.get_white_label_config

- **Route**: `GET /white-label`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_white_label_config(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `WhiteLabelConfigEnvelope`
- **Returns (raw)**: `ApiResult[WhiteLabelConfigEnvelope, GetWhiteLabelConfigErrorBody]`
- **Error**: `GetWhiteLabelConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WhiteLabelConfigEnvelope` | `aidelly_ai/models/white_label_config_envelope.py` |
| `GetWhiteLabelConfigErrorBody` | `aidelly_ai/errors/get_white_label_config_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.white_label.update_white_label_config

- **Route**: `PATCH /white-label`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_white_label_config(idempotency_key: str, body: WhiteLabelRequest | WhiteLabelRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `WhiteLabelConfigEnvelope`
- **Returns (raw)**: `ApiResult[WhiteLabelConfigEnvelope, UpdateWhiteLabelConfigErrorBody]`
- **Error**: `UpdateWhiteLabelConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WhiteLabelRequest` | `aidelly_ai/models/white_label_request.py` |
| `WhiteLabelRequestDict` | `aidelly_ai/models/white_label_request.py` |
| `WhiteLabelConfigEnvelope` | `aidelly_ai/models/white_label_config_envelope.py` |
| `UpdateWhiteLabelConfigErrorBody` | `aidelly_ai/errors/update_white_label_config_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

