<!-- Generated file — do not edit; regenerated with the SDK. -->

# Accounts — operations

Accessor: `client.accounts` · Source: `aidelly_ai/apis/accounts.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.accounts.list_accounts

- **Route**: `GET /accounts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_accounts(x_aidelly_workspace_id: UUID, *, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_aidelly_workspace_id`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `AccountsEnvelope`
- **Returns (raw)**: `ApiResult[AccountsEnvelope, ListAccountsErrorBody]`
- **Error**: `ListAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountsEnvelope` | `aidelly_ai/models/accounts_envelope.py` |
| `ListAccountsErrorBody` | `aidelly_ai/errors/list_accounts_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.accounts.list_connection_attempts

- **Route**: `GET /connection-attempts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_connection_attempts(x_aidelly_workspace_id: UUID, *, limit: int | None = 50, outcome: OutcomeOrStr | None = None, cursor: str | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_aidelly_workspace_id`
- **Params**: `limit` — query · `outcome` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `ConnectionAttemptsResponse`
- **Returns (raw)**: `ApiResult[ConnectionAttemptsResponse, ListConnectionAttemptsErrorBody]`
- **Error**: `ListConnectionAttemptsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OutcomeOrStr` | `aidelly_ai/models/enums/outcome.py` |
| `ConnectionAttemptsResponse` | `aidelly_ai/models/connection_attempts_response.py` |
| `ListConnectionAttemptsErrorBody` | `aidelly_ai/errors/list_connection_attempts_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.accounts.list_pinterest_boards

- **Route**: `GET /accounts/pinterest/boards`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_pinterest_boards(x_aidelly_workspace_id: UUID, *, page_size: int | None = 50, bookmark: str | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_aidelly_workspace_id`
- **Params**: `page_size` — query · `bookmark` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `AccountsPinterestBoardsResponse`
- **Returns (raw)**: `ApiResult[AccountsPinterestBoardsResponse, ListPinterestBoardsErrorBody]`
- **Error**: `ListPinterestBoardsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountsPinterestBoardsResponse` | `aidelly_ai/models/accounts_pinterest_boards_response.py` |
| `ListPinterestBoardsErrorBody` | `aidelly_ai/errors/list_pinterest_boards_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

