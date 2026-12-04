from __future__ import annotations

from uuid import UUID

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_workspace_error import CreateWorkspaceErrorBody, create_workspace_error_mapper
from ..errors.delete_workspace_error import DeleteWorkspaceErrorBody, delete_workspace_error_mapper
from ..errors.get_agency_overview_error import GetAgencyOverviewErrorBody, get_agency_overview_error_mapper
from ..errors.get_workspace_error import GetWorkspaceErrorBody, get_workspace_error_mapper
from ..errors.invite_workspace_member_error import InviteWorkspaceMemberErrorBody, invite_workspace_member_error_mapper
from ..errors.list_workspace_members_error import ListWorkspaceMembersErrorBody, list_workspace_members_error_mapper
from ..errors.list_workspaces_error import ListWorkspacesErrorBody, list_workspaces_error_mapper
from ..errors.remove_workspace_member_error import RemoveWorkspaceMemberErrorBody, remove_workspace_member_error_mapper
from ..errors.revoke_workspace_invitation_error import (
    RevokeWorkspaceInvitationErrorBody,
    revoke_workspace_invitation_error_mapper,
)
from ..errors.update_workspace_error import UpdateWorkspaceErrorBody, update_workspace_error_mapper
from ..errors.update_workspace_member_error import UpdateWorkspaceMemberErrorBody, update_workspace_member_error_mapper
from ..models.agency_overview_response import AgencyOverviewResponse
from ..models.workspaces_envelope import WorkspacesEnvelope
from ..models.workspaces_invitations_request import WorkspacesInvitationsRequest, WorkspacesInvitationsRequestDict
from ..models.workspaces_invitations_request_revoke_workspace_invitation import (
    WorkspacesInvitationsRequestRevokeWorkspaceInvitation,
    WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict,
)
from ..models.workspaces_invitations_response import WorkspacesInvitationsResponse
from ..models.workspaces_invitations_response_revoke_workspace_invitation import (
    WorkspacesInvitationsResponseRevokeWorkspaceInvitation,
)
from ..models.workspaces_members_request import WorkspacesMembersRequest, WorkspacesMembersRequestDict
from ..models.workspaces_members_response import WorkspacesMembersResponse
from ..models.workspaces_members_response_remove_workspace_member import WorkspacesMembersResponseRemoveWorkspaceMember
from ..models.workspaces_members_response_update_workspace_member import WorkspacesMembersResponseUpdateWorkspaceMember
from ..models.workspaces_request import WorkspacesRequest, WorkspacesRequestDict
from ..models.workspaces_request_update_workspace import (
    WorkspacesRequestUpdateWorkspace,
    WorkspacesRequestUpdateWorkspaceDict,
)
from ..models.workspaces_response import WorkspacesResponse
from ..models.workspaces_response_delete_workspace import WorkspacesResponseDeleteWorkspace
from ..models.workspaces_response_get_workspace import WorkspacesResponseGetWorkspace
from ..models.workspaces_response_update_workspace import WorkspacesResponseUpdateWorkspace
from ..server.server import Server


class Workspaces:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkspacesWithRawResponse(client, server, auth)

    def create_workspace(
        self,
        idempotency_key: str,
        body: WorkspacesRequest | WorkspacesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesResponse:
        """Create a new workspace owned by the API key owner. Retry-safe: a repeat call with the same idempotency_key
        returns the original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.create_workspace(idempotency_key, body, request_options=request_options))

    def delete_workspace(
        self,
        workspace_id: UUID,
        confirm_name: str,
        idempotency_key: str,
        *,
        reason: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesResponseDeleteWorkspace:
        """Soft-delete a workspace. confirm_name has to match the workspace name exactly. Retry-safe: a repeat call with
        the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            confirm_name: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.delete_workspace(
                workspace_id, confirm_name, idempotency_key, reason=reason, request_options=request_options
            ),
        )

    def get_agency_overview(
        self, *, tz: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> AgencyOverviewResponse:
        """Returns aggregated metrics across every workspace the caller may see — the same data as the in-app agency
        Command Center: today's queue (with the next upcoming post), failures from the last 24 hours (with error codes
        and timestamps), pending approvals (content + team), inbox backlog split into comments and DMs, and credit burn
        for the current UTC calendar month.

        Eligibility matches the dashboard: Agency-plan owners see their owned workspaces; workspace admins qualify only
        when they administer more than one workspace under an Agency-plan owner. Other callers get 403. Requires a
        workspace-UNSCOPED API key (400 otherwise).

        Args:
            tz: IANA timezone for day boundary calculation (e.g., America/New_York). Defaults to UTC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Agency metrics overview

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.get_agency_overview(tz=tz, request_options=request_options))

    def get_workspace(
        self, workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> WorkspacesResponseGetWorkspace:
        """Read one workspace the API key can access. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace details

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.get_workspace(workspace_id, request_options=request_options))

    def invite_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesInvitationsRequest | WorkspacesInvitationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesInvitationsResponse:
        """Invite a member or client to a workspace. Returns the invitation URL and, by default, emails the invitation
        to the invitee; send_email=false creates the invitation without sending the email. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Invitation created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.invite_workspace_member(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    def list_workspace_members(
        self, workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> WorkspacesMembersResponse:
        """List a workspace's active members and pending invitations. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace team roster

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.list_workspace_members(workspace_id, request_options=request_options))

    def list_workspaces(self, *, request_options: RequestOptionsOrDict | None = None) -> WorkspacesEnvelope:
        """Returns workspace IDs available to this API key.

        Use the returned ``id`` as ``x-aidelly-workspace-id`` or MCP ``workspace_id`` before creating posts when the
        account has multiple workspaces.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace list

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.list_workspaces(request_options=request_options))

    def remove_workspace_member(
        self,
        workspace_id: UUID,
        user_id: UUID,
        idempotency_key: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesMembersResponseRemoveWorkspaceMember:
        """Remove a member from a workspace, ending their access to it. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            user_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Member removed

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.remove_workspace_member(
                workspace_id, user_id, idempotency_key, request_options=request_options
            ),
        )

    def revoke_workspace_invitation(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: (
            WorkspacesInvitationsRequestRevokeWorkspaceInvitation
            | WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesInvitationsResponseRevokeWorkspaceInvitation:
        """Revoke a pending workspace invitation so it can no longer be accepted. Retry-safe: a repeat call with the
        same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Invitation revoked

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.revoke_workspace_invitation(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    def update_workspace(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesResponseUpdateWorkspace:
        """Update a workspace's name, archive state, kind, or mode. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.update_workspace(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    def update_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesMembersRequest | WorkspacesMembersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesMembersResponseUpdateWorkspaceMember:
        """Change a workspace member's role, which changes what they can access. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Member role updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.update_workspace_member(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WorkspacesWithRawResponse:
        return self._with_raw_response


class AsyncWorkspaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkspacesWithRawResponse(client, server, auth)

    async def create_workspace(
        self,
        idempotency_key: str,
        body: WorkspacesRequest | WorkspacesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesResponse:
        """Create a new workspace owned by the API key owner. Retry-safe: a repeat call with the same idempotency_key
        returns the original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_workspace(idempotency_key, body, request_options=request_options)
        )

    async def delete_workspace(
        self,
        workspace_id: UUID,
        confirm_name: str,
        idempotency_key: str,
        *,
        reason: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesResponseDeleteWorkspace:
        """Soft-delete a workspace. confirm_name has to match the workspace name exactly. Retry-safe: a repeat call with
        the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            confirm_name: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workspace(
                workspace_id, confirm_name, idempotency_key, reason=reason, request_options=request_options
            ),
        )

    async def get_agency_overview(
        self, *, tz: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AgencyOverviewResponse:
        """Returns aggregated metrics across every workspace the caller may see — the same data as the in-app agency
        Command Center: today's queue (with the next upcoming post), failures from the last 24 hours (with error codes
        and timestamps), pending approvals (content + team), inbox backlog split into comments and DMs, and credit burn
        for the current UTC calendar month.

        Eligibility matches the dashboard: Agency-plan owners see their owned workspaces; workspace admins qualify only
        when they administer more than one workspace under an Agency-plan owner. Other callers get 403. Requires a
        workspace-UNSCOPED API key (400 otherwise).

        Args:
            tz: IANA timezone for day boundary calculation (e.g., America/New_York). Defaults to UTC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Agency metrics overview

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.get_agency_overview(tz=tz, request_options=request_options))

    async def get_workspace(
        self, workspace_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkspacesResponseGetWorkspace:
        """Read one workspace the API key can access. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace details

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.get_workspace(workspace_id, request_options=request_options))

    async def invite_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesInvitationsRequest | WorkspacesInvitationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesInvitationsResponse:
        """Invite a member or client to a workspace. Returns the invitation URL and, by default, emails the invitation
        to the invitee; send_email=false creates the invitation without sending the email. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Invitation created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.invite_workspace_member(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    async def list_workspace_members(
        self, workspace_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkspacesMembersResponse:
        """List a workspace's active members and pending invitations. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace team roster

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_workspace_members(workspace_id, request_options=request_options)
        )

    async def list_workspaces(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> WorkspacesEnvelope:
        """Returns workspace IDs available to this API key.

        Use the returned ``id`` as ``x-aidelly-workspace-id`` or MCP ``workspace_id`` before creating posts when the
        account has multiple workspaces.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace list

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.list_workspaces(request_options=request_options))

    async def remove_workspace_member(
        self,
        workspace_id: UUID,
        user_id: UUID,
        idempotency_key: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesMembersResponseRemoveWorkspaceMember:
        """Remove a member from a workspace, ending their access to it. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            user_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Member removed

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_workspace_member(
                workspace_id, user_id, idempotency_key, request_options=request_options
            ),
        )

    async def revoke_workspace_invitation(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: (
            WorkspacesInvitationsRequestRevokeWorkspaceInvitation
            | WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesInvitationsResponseRevokeWorkspaceInvitation:
        """Revoke a pending workspace invitation so it can no longer be accepted. Retry-safe: a repeat call with the
        same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Invitation revoked

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.revoke_workspace_invitation(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    async def update_workspace(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesResponseUpdateWorkspace:
        """Update a workspace's name, archive state, kind, or mode. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Workspace updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.update_workspace(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    async def update_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesMembersRequest | WorkspacesMembersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesMembersResponseUpdateWorkspaceMember:
        """Change a workspace member's role, which changes what they can access. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Member role updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.update_workspace_member(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkspacesWithRawResponse:
        return self._with_raw_response


class WorkspacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_workspace(
        self,
        idempotency_key: str,
        body: WorkspacesRequest | WorkspacesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesResponse, CreateWorkspaceErrorBody]:
        """Create a new workspace owned by the API key owner. Retry-safe: a repeat call with the same idempotency_key
        returns the original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesRequest | WorkspacesRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesResponse],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    def delete_workspace(
        self,
        workspace_id: UUID,
        confirm_name: str,
        idempotency_key: str,
        *,
        reason: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesResponseDeleteWorkspace, DeleteWorkspaceErrorBody]:
        """Soft-delete a workspace. confirm_name has to match the workspace name exactly. Retry-safe: a repeat call with
        the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            confirm_name: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            query_params=[param[str]("confirm_name", confirm_name), param[str | None]("reason", reason)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesResponseDeleteWorkspace],
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    def get_agency_overview(
        self, *, tz: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AgencyOverviewResponse, GetAgencyOverviewErrorBody]:
        """Returns aggregated metrics across every workspace the caller may see — the same data as the in-app agency
        Command Center: today's queue (with the next upcoming post), failures from the last 24 hours (with error codes
        and timestamps), pending approvals (content + team), inbox backlog split into comments and DMs, and credit burn
        for the current UTC calendar month.

        Eligibility matches the dashboard: Agency-plan owners see their owned workspaces; workspace admins qualify only
        when they administer more than one workspace under an Agency-plan owner. Other callers get 403. Requires a
        workspace-UNSCOPED API key (400 otherwise).

        Args:
            tz: IANA timezone for day boundary calculation (e.g., America/New_York). Defaults to UTC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agency/overview"),
            query_params=[param[str | None]("tz", tz)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[AgencyOverviewResponse],
            error_mapper=get_agency_overview_error_mapper,
            request_options=request_options,
        )

    def get_workspace(
        self, workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesResponseGetWorkspace, GetWorkspaceErrorBody]:
        """Read one workspace the API key can access. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesResponseGetWorkspace],
            error_mapper=get_workspace_error_mapper,
            request_options=request_options,
        )

    def invite_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesInvitationsRequest | WorkspacesInvitationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesInvitationsResponse, InviteWorkspaceMemberErrorBody]:
        """Invite a member or client to a workspace. Returns the invitation URL and, by default, emails the invitation
        to the invitee; send_email=false creates the invitation without sending the email. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/invitations"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesInvitationsRequest | WorkspacesInvitationsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesInvitationsResponse],
            error_mapper=invite_workspace_member_error_mapper,
            request_options=request_options,
        )

    def list_workspace_members(
        self, workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesMembersResponse, ListWorkspaceMembersErrorBody]:
        """List a workspace's active members and pending invitations. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/members"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesMembersResponse],
            error_mapper=list_workspace_members_error_mapper,
            request_options=request_options,
        )

    def list_workspaces(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesEnvelope, ListWorkspacesErrorBody]:
        """Returns workspace IDs available to this API key.

        Use the returned ``id`` as ``x-aidelly-workspace-id`` or MCP ``workspace_id`` before creating posts when the
        account has multiple workspaces.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesEnvelope],
            error_mapper=list_workspaces_error_mapper,
            request_options=request_options,
        )

    def remove_workspace_member(
        self,
        workspace_id: UUID,
        user_id: UUID,
        idempotency_key: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesMembersResponseRemoveWorkspaceMember, RemoveWorkspaceMemberErrorBody]:
        """Remove a member from a workspace, ending their access to it. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            user_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/members"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            query_params=[param[UUID]("user_id", user_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesMembersResponseRemoveWorkspaceMember],
            error_mapper=remove_workspace_member_error_mapper,
            request_options=request_options,
        )

    def revoke_workspace_invitation(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: (
            WorkspacesInvitationsRequestRevokeWorkspaceInvitation
            | WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesInvitationsResponseRevokeWorkspaceInvitation, RevokeWorkspaceInvitationErrorBody]:
        """Revoke a pending workspace invitation so it can no longer be accepted. Retry-safe: a repeat call with the
        same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/invitations"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[
                (
                    WorkspacesInvitationsRequestRevokeWorkspaceInvitation
                    | WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict
                )
            ](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesInvitationsResponseRevokeWorkspaceInvitation],
            error_mapper=revoke_workspace_invitation_error_mapper,
            request_options=request_options,
        )

    def update_workspace(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesResponseUpdateWorkspace, UpdateWorkspaceErrorBody]:
        """Update a workspace's name, archive state, kind, or mode. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesResponseUpdateWorkspace],
            error_mapper=update_workspace_error_mapper,
            request_options=request_options,
        )

    def update_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesMembersRequest | WorkspacesMembersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesMembersResponseUpdateWorkspaceMember, UpdateWorkspaceMemberErrorBody]:
        """Change a workspace member's role, which changes what they can access. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/workspaces/{workspaceId}/members"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesMembersRequest | WorkspacesMembersRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesMembersResponseUpdateWorkspaceMember],
            error_mapper=update_workspace_member_error_mapper,
            request_options=request_options,
        )


class AsyncWorkspacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_workspace(
        self,
        idempotency_key: str,
        body: WorkspacesRequest | WorkspacesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesResponse, CreateWorkspaceErrorBody]:
        """Create a new workspace owned by the API key owner. Retry-safe: a repeat call with the same idempotency_key
        returns the original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesRequest | WorkspacesRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesResponse],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace(
        self,
        workspace_id: UUID,
        confirm_name: str,
        idempotency_key: str,
        *,
        reason: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesResponseDeleteWorkspace, DeleteWorkspaceErrorBody]:
        """Soft-delete a workspace. confirm_name has to match the workspace name exactly. Retry-safe: a repeat call with
        the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            confirm_name: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            query_params=[param[str]("confirm_name", confirm_name), param[str | None]("reason", reason)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesResponseDeleteWorkspace],
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    async def get_agency_overview(
        self, *, tz: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AgencyOverviewResponse, GetAgencyOverviewErrorBody]:
        """Returns aggregated metrics across every workspace the caller may see — the same data as the in-app agency
        Command Center: today's queue (with the next upcoming post), failures from the last 24 hours (with error codes
        and timestamps), pending approvals (content + team), inbox backlog split into comments and DMs, and credit burn
        for the current UTC calendar month.

        Eligibility matches the dashboard: Agency-plan owners see their owned workspaces; workspace admins qualify only
        when they administer more than one workspace under an Agency-plan owner. Other callers get 403. Requires a
        workspace-UNSCOPED API key (400 otherwise).

        Args:
            tz: IANA timezone for day boundary calculation (e.g., America/New_York). Defaults to UTC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agency/overview"),
            query_params=[param[str | None]("tz", tz)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[AgencyOverviewResponse],
            error_mapper=get_agency_overview_error_mapper,
            request_options=request_options,
        )

    async def get_workspace(
        self, workspace_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesResponseGetWorkspace, GetWorkspaceErrorBody]:
        """Read one workspace the API key can access. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesResponseGetWorkspace],
            error_mapper=get_workspace_error_mapper,
            request_options=request_options,
        )

    async def invite_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesInvitationsRequest | WorkspacesInvitationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesInvitationsResponse, InviteWorkspaceMemberErrorBody]:
        """Invite a member or client to a workspace. Returns the invitation URL and, by default, emails the invitation
        to the invitee; send_email=false creates the invitation without sending the email. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{workspaceId}/invitations"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesInvitationsRequest | WorkspacesInvitationsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesInvitationsResponse],
            error_mapper=invite_workspace_member_error_mapper,
            request_options=request_options,
        )

    async def list_workspace_members(
        self, workspace_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesMembersResponse, ListWorkspaceMembersErrorBody]:
        """List a workspace's active members and pending invitations. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/members"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesMembersResponse],
            error_mapper=list_workspace_members_error_mapper,
            request_options=request_options,
        )

    async def list_workspaces(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesEnvelope, ListWorkspacesErrorBody]:
        """Returns workspace IDs available to this API key.

        Use the returned ``id`` as ``x-aidelly-workspace-id`` or MCP ``workspace_id`` before creating posts when the
        account has multiple workspaces.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesEnvelope],
            error_mapper=list_workspaces_error_mapper,
            request_options=request_options,
        )

    async def remove_workspace_member(
        self,
        workspace_id: UUID,
        user_id: UUID,
        idempotency_key: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesMembersResponseRemoveWorkspaceMember, RemoveWorkspaceMemberErrorBody]:
        """Remove a member from a workspace, ending their access to it. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            user_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/members"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            query_params=[param[UUID]("user_id", user_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesMembersResponseRemoveWorkspaceMember],
            error_mapper=remove_workspace_member_error_mapper,
            request_options=request_options,
        )

    async def revoke_workspace_invitation(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: (
            WorkspacesInvitationsRequestRevokeWorkspaceInvitation
            | WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesInvitationsResponseRevokeWorkspaceInvitation, RevokeWorkspaceInvitationErrorBody]:
        """Revoke a pending workspace invitation so it can no longer be accepted. Retry-safe: a repeat call with the
        same idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{workspaceId}/invitations"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[
                (
                    WorkspacesInvitationsRequestRevokeWorkspaceInvitation
                    | WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict
                )
            ](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesInvitationsResponseRevokeWorkspaceInvitation],
            error_mapper=revoke_workspace_invitation_error_mapper,
            request_options=request_options,
        )

    async def update_workspace(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesResponseUpdateWorkspace, UpdateWorkspaceErrorBody]:
        """Update a workspace's name, archive state, kind, or mode. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/workspaces/{workspaceId}"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesRequestUpdateWorkspace | WorkspacesRequestUpdateWorkspaceDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesResponseUpdateWorkspace],
            error_mapper=update_workspace_error_mapper,
            request_options=request_options,
        )

    async def update_workspace_member(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesMembersRequest | WorkspacesMembersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesMembersResponseUpdateWorkspaceMember, UpdateWorkspaceMemberErrorBody]:
        """Change a workspace member's role, which changes what they can access. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            workspace_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/workspaces/{workspaceId}/members"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesMembersRequest | WorkspacesMembersRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesMembersResponseUpdateWorkspaceMember],
            error_mapper=update_workspace_member_error_mapper,
            request_options=request_options,
        )
