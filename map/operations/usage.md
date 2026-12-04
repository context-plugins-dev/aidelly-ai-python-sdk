<!-- Generated file — do not edit; regenerated with the SDK. -->

# Usage — operations

Accessor: `client.usage` · Source: `aidelly_ai/apis/usage.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.usage.get_ai_credit_balance

- **Route**: `GET /ai-credits`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_ai_credit_balance(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AiCreditBalanceEnvelope`
- **Returns (raw)**: `ApiResult[AiCreditBalanceEnvelope, GetAiCreditBalanceErrorBody]`
- **Error**: `GetAiCreditBalanceErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AiCreditBalanceEnvelope` | `aidelly_ai/models/ai_credit_balance_envelope.py` |
| `GetAiCreditBalanceErrorBody` | `aidelly_ai/errors/get_ai_credit_balance_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.usage.get_usage

- **Route**: `GET /usage`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_usage(*, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetUsageErrorBody]`
- **Error**: `GetUsageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetUsageErrorBody` | `aidelly_ai/errors/get_usage_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

