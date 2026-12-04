<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workspaces — operations

Accessor: `client.workspaces` · Source: `aidelly_ai/apis/workspaces.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workspaces.create_workspace

- **Route**: `POST /workspaces`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_workspace(idempotency_key: str, body: WorkspacesRequest | WorkspacesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `WorkspacesResponse`
- **Returns (raw)**: `ApiResult[WorkspacesResponse, CreateWorkspaceErrorBody]`
- **Error**: `CreateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesRequest` | `aidelly_ai/models/workspaces_request.py` |
| `WorkspacesRequestDict` | `aidelly_ai/models/workspaces_request.py` |
| `WorkspacesResponse` | `aidelly_ai/models/workspaces_response.py` |
| `CreateWorkspaceErrorBody` | `aidelly_ai/errors/create_workspace_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.delete_workspace

- **Route**: `DELETE /workspaces/{workspaceId}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_workspace(workspace_id: UUID, confirm_name: str, idempotency_key: str, *, reason: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `confirm_name`, `idempotency_key`
- **Params**: `workspace_id` — path `workspaceId` · `confirm_name` — query · `reason` — query · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `WorkspacesResponseDeleteWorkspace`
- **Returns (raw)**: `ApiResult[WorkspacesResponseDeleteWorkspace, DeleteWorkspaceErrorBody]`
- **Error**: `DeleteWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesResponseDeleteWorkspace` | `aidelly_ai/models/workspaces_response_delete_workspace.py` |
| `DeleteWorkspaceErrorBody` | `aidelly_ai/errors/delete_workspace_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.get_agency_overview

- **Route**: `GET /agency/overview`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_agency_overview(*, tz: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tz` — query
- **Returns (parsed)**: `AgencyOverviewResponse`
- **Returns (raw)**: `ApiResult[AgencyOverviewResponse, GetAgencyOverviewErrorBody]`
- **Error**: `GetAgencyOverviewErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgencyOverviewResponse` | `aidelly_ai/models/agency_overview_response.py` |
| `GetAgencyOverviewErrorBody` | `aidelly_ai/errors/get_agency_overview_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.get_workspace

- **Route**: `GET /workspaces/{workspaceId}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_workspace(workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `WorkspacesResponseGetWorkspace`
- **Returns (raw)**: `ApiResult[WorkspacesResponseGetWorkspace, GetWorkspaceErrorBody]`
- **Error**: `GetWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesResponseGetWorkspace` | `aidelly_ai/models/workspaces_response_get_workspace.py` |
| `GetWorkspaceErrorBody` | `aidelly_ai/errors/get_workspace_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.invite_workspace_member

- **Route**: `POST /workspaces/{workspaceId}/invitations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def invite_workspace_member(workspace_id: UUID, idempotency_key: str, body: WorkspacesInvitationsRequest | WorkspacesInvitationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `idempotency_key`, `body`
- **Params**: `workspace_id` — path `workspaceId` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `WorkspacesInvitationsResponse`
- **Returns (raw)**: `ApiResult[WorkspacesInvitationsResponse, InviteWorkspaceMemberErrorBody]`
- **Error**: `InviteWorkspaceMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesInvitationsRequest` | `aidelly_ai/models/workspaces_invitations_request.py` |
| `WorkspacesInvitationsRequestDict` | `aidelly_ai/models/workspaces_invitations_request.py` |
| `WorkspacesInvitationsResponse` | `aidelly_ai/models/workspaces_invitations_response.py` |
| `InviteWorkspaceMemberErrorBody` | `aidelly_ai/errors/invite_workspace_member_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.list_workspace_members

- **Route**: `GET /workspaces/{workspaceId}/members`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_workspace_members(workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId`
- **Returns (parsed)**: `WorkspacesMembersResponse`
- **Returns (raw)**: `ApiResult[WorkspacesMembersResponse, ListWorkspaceMembersErrorBody]`
- **Error**: `ListWorkspaceMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesMembersResponse` | `aidelly_ai/models/workspaces_members_response.py` |
| `ListWorkspaceMembersErrorBody` | `aidelly_ai/errors/list_workspace_members_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.list_workspaces

- **Route**: `GET /workspaces`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_workspaces(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `WorkspacesEnvelope`
- **Returns (raw)**: `ApiResult[WorkspacesEnvelope, ListWorkspacesErrorBody]`
- **Error**: `ListWorkspacesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesEnvelope` | `aidelly_ai/models/workspaces_envelope.py` |
| `ListWorkspacesErrorBody` | `aidelly_ai/errors/list_workspaces_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.remove_workspace_member

- **Route**: `DELETE /workspaces/{workspaceId}/members`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def remove_workspace_member(workspace_id: UUID, user_id: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `user_id`, `idempotency_key`
- **Params**: `workspace_id` — path `workspaceId` · `user_id` — query · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `WorkspacesMembersResponseRemoveWorkspaceMember`
- **Returns (raw)**: `ApiResult[WorkspacesMembersResponseRemoveWorkspaceMember, RemoveWorkspaceMemberErrorBody]`
- **Error**: `RemoveWorkspaceMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesMembersResponseRemoveWorkspaceMember` | `aidelly_ai/models/workspaces_members_response_remove_workspace_member.py` |
| `RemoveWorkspaceMemberErrorBody` | `aidelly_ai/errors/remove_workspace_member_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.revoke_workspace_invitation

- **Route**: `DELETE /workspaces/{workspaceId}/invitations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def revoke_workspace_invitation(workspace_id: UUID, idempotency_key: str, body: WorkspacesInvitationsRequestRevokeWorkspaceInvitation | WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `idempotency_key`, `body`
- **Params**: `workspace_id` — path `workspaceId` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `WorkspacesInvitationsResponseRevokeWorkspaceInvitation`
- **Returns (raw)**: `ApiResult[WorkspacesInvitationsResponseRevokeWorkspaceInvitation, RevokeWorkspaceInvitationErrorBody]`
- **Error**: `RevokeWorkspaceInvitationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesInvitationsRequestRevokeWorkspaceInvitation` | `aidelly_ai/models/workspaces_invitations_request_revoke_workspace_invitation.py` |
| `WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict` | `aidelly_ai/models/workspaces_invitations_request_revoke_workspace_invitation.py` |
| `WorkspacesInvitationsResponseRevokeWorkspaceInvitation` | `aidelly_ai/models/workspaces_invitations_response_revoke_workspace_invitation.py` |
| `RevokeWorkspaceInvitationErrorBody` | `aidelly_ai/errors/revoke_workspace_invitation_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.update_workspace

- **Route**: `PATCH /workspaces/{workspaceId}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_workspace(workspace_id: UUID, idempotency_key: str, body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `idempotency_key`, `body`
- **Params**: `workspace_id` — path `workspaceId` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `WorkspacesResponseUpdateWorkspace`
- **Returns (raw)**: `ApiResult[WorkspacesResponseUpdateWorkspace, UpdateWorkspaceErrorBody]`
- **Error**: `UpdateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesRequestUpdateWorkspace` | `aidelly_ai/models/workspaces_request_update_workspace.py` |
| `WorkspacesRequestUpdateWorkspaceDict` | `aidelly_ai/models/workspaces_request_update_workspace.py` |
| `WorkspacesResponseUpdateWorkspace` | `aidelly_ai/models/workspaces_response_update_workspace.py` |
| `UpdateWorkspaceErrorBody` | `aidelly_ai/errors/update_workspace_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.workspaces.update_workspace_member

- **Route**: `PATCH /workspaces/{workspaceId}/members`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_workspace_member(workspace_id: UUID, idempotency_key: str, body: WorkspacesMembersRequest | WorkspacesMembersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `idempotency_key`, `body`
- **Params**: `workspace_id` — path `workspaceId` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `WorkspacesMembersResponseUpdateWorkspaceMember`
- **Returns (raw)**: `ApiResult[WorkspacesMembersResponseUpdateWorkspaceMember, UpdateWorkspaceMemberErrorBody]`
- **Error**: `UpdateWorkspaceMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesMembersRequest` | `aidelly_ai/models/workspaces_members_request.py` |
| `WorkspacesMembersRequestDict` | `aidelly_ai/models/workspaces_members_request.py` |
| `WorkspacesMembersResponseUpdateWorkspaceMember` | `aidelly_ai/models/workspaces_members_response_update_workspace_member.py` |
| `UpdateWorkspaceMemberErrorBody` | `aidelly_ai/errors/update_workspace_member_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

