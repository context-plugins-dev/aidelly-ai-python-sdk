<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApprovalSettings — operations

Accessor: `client.approval_settings` · Source: `aidelly_ai/apis/approval_settings.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.approval_settings.get_approval_settings

- **Route**: `GET /workspaces/{workspaceId}/approval-settings`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_approval_settings(workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `WorkspacesApprovalSettingsResponse`
- **Returns (raw)**: `ApiResult[WorkspacesApprovalSettingsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WorkspacesApprovalSettingsResponse` | `aidelly_ai/models/workspaces_approval_settings_response.py` |

### client.approval_settings.update_approval_settings

- **Route**: `PATCH /workspaces/{workspaceId}/approval-settings`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_approval_settings(workspace_id: UUID, idempotency_key: str, body: WorkspacesApprovalSettingsRequest | WorkspacesApprovalSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `idempotency_key`, `body`
- **Params**: `workspace_id` — path `workspaceId` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `WorkspacesApprovalSettingsResponseUpdateApprovalSettings`
- **Returns (raw)**: `ApiResult[WorkspacesApprovalSettingsResponseUpdateApprovalSettings, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WorkspacesApprovalSettingsRequest` | `aidelly_ai/models/workspaces_approval_settings_request.py` |
| `WorkspacesApprovalSettingsRequestDict` | `aidelly_ai/models/workspaces_approval_settings_request.py` |
| `WorkspacesApprovalSettingsResponseUpdateApprovalSettings` | `aidelly_ai/models/workspaces_approval_settings_response_update_approval_settings.py` |

