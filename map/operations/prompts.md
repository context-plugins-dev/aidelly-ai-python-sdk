<!-- Generated file — do not edit; regenerated with the SDK. -->

# Prompts — operations

Accessor: `client.prompts` · Source: `aidelly_ai/apis/prompts.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.prompts.list_prompts

- **Route**: `GET /prompts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_prompts(*, limit: int | None = 20, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListPromptsErrorBody]`
- **Error**: `ListPromptsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListPromptsErrorBody` | `aidelly_ai/errors/list_prompts_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.prompts.run_prompt

- **Route**: `POST /prompts/{id}/run`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def run_prompt(id_: UUID, idempotency_key: str, body: PromptsRunRequest | PromptsRunRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, RunPromptErrorBody]`
- **Error**: `RunPromptErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PromptsRunRequest` | `aidelly_ai/models/prompts_run_request.py` |
| `PromptsRunRequestDict` | `aidelly_ai/models/prompts_run_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `RunPromptErrorBody` | `aidelly_ai/errors/run_prompt_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

