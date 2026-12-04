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
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.workspaces_approval_settings_request import (
    WorkspacesApprovalSettingsRequest,
    WorkspacesApprovalSettingsRequestDict,
)
from ..models.workspaces_approval_settings_response import WorkspacesApprovalSettingsResponse
from ..models.workspaces_approval_settings_response_update_approval_settings import (
    WorkspacesApprovalSettingsResponseUpdateApprovalSettings,
)
from ..server.server import Server


class ApprovalSettings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApprovalSettingsWithRawResponse(client, server, auth)

    def get_approval_settings(
        self, workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> WorkspacesApprovalSettingsResponse:
        """Read the workspace's approval settings for member submissions and owner review. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current settings

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_approval_settings(workspace_id, request_options=request_options))

    def update_approval_settings(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesApprovalSettingsRequest | WorkspacesApprovalSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspacesApprovalSettingsResponseUpdateApprovalSettings:
        """Public API preview. Workspace settings editors may update team approval fields. Only the workspace owner may
        update ``requireOwnerReview``.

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
            Updated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_approval_settings(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ApprovalSettingsWithRawResponse:
        return self._with_raw_response


class AsyncApprovalSettings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApprovalSettingsWithRawResponse(client, server, auth)

    async def get_approval_settings(
        self, workspace_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkspacesApprovalSettingsResponse:
        """Read the workspace's approval settings for member submissions and owner review. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current settings

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_approval_settings(workspace_id, request_options=request_options)
        )

    async def update_approval_settings(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesApprovalSettingsRequest | WorkspacesApprovalSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspacesApprovalSettingsResponseUpdateApprovalSettings:
        """Public API preview. Workspace settings editors may update team approval fields. Only the workspace owner may
        update ``requireOwnerReview``.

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
            Updated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_approval_settings(
                workspace_id, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApprovalSettingsWithRawResponse:
        return self._with_raw_response


class ApprovalSettingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_approval_settings(
        self, workspace_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesApprovalSettingsResponse, RawError]:
        """Read the workspace's approval settings for member submissions and owner review. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/approval-settings"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesApprovalSettingsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_approval_settings(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesApprovalSettingsRequest | WorkspacesApprovalSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesApprovalSettingsResponseUpdateApprovalSettings, RawError]:
        """Public API preview. Workspace settings editors may update team approval fields. Only the workspace owner may
        update ``requireOwnerReview``.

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
            url_template=self._server.default("/workspaces/{workspaceId}/approval-settings"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesApprovalSettingsRequest | WorkspacesApprovalSettingsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WorkspacesApprovalSettingsResponseUpdateApprovalSettings],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncApprovalSettingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_approval_settings(
        self, workspace_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspacesApprovalSettingsResponse, RawError]:
        """Read the workspace's approval settings for member submissions and owner review. Read-only.

        Args:
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{workspaceId}/approval-settings"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesApprovalSettingsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_approval_settings(
        self,
        workspace_id: UUID,
        idempotency_key: str,
        body: WorkspacesApprovalSettingsRequest | WorkspacesApprovalSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspacesApprovalSettingsResponseUpdateApprovalSettings, RawError]:
        """Public API preview. Workspace settings editors may update team approval fields. Only the workspace owner may
        update ``requireOwnerReview``.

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
            url_template=self._server.default("/workspaces/{workspaceId}/approval-settings"),
            path_params=[param[UUID]("workspaceId", workspace_id)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WorkspacesApprovalSettingsRequest | WorkspacesApprovalSettingsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WorkspacesApprovalSettingsResponseUpdateApprovalSettings],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
