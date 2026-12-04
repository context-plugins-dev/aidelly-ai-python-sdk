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
from ..models.post_approval_action_request import PostApprovalActionRequest, PostApprovalActionRequestDict
from ..models.posts_approvals_events_response import PostsApprovalsEventsResponse
from ..models.posts_approvals_response import PostsApprovalsResponse
from ..models.posts_approvals_response_action_post_approval import PostsApprovalsResponseActionPostApproval
from ..server.server import Server


class PostApprovals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PostApprovalsWithRawResponse(client, server, auth)

    def action_post_approval(
        self,
        idempotency_key: str,
        body: PostApprovalActionRequest | PostApprovalActionRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostsApprovalsResponseActionPostApproval:
        """Owner / admin / designated approver only. ``action`` is ``approve`` or ``reject``; ``comment`` is optional
        for both. Bulk variants accept ``post_ids`` (array) for queue-clearing. Rejecting returns the post to its author
        as an editable draft: ``approval_status`` becomes ``rejected`` with the comment as ``rejection_reason``, the
        post keeps its schedule but never publishes until it is resubmitted and approved. (Before October 2026 a
        rejected post was also canceled.)

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Action recorded

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.action_post_approval(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_pending_approvals(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> PostsApprovalsResponse:
        """Returns posts with ``approval_status = pending`` plus the viewer's role + canReview flag so the caller can
        render approve/reject controls only when appropriate.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pending approvals

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_pending_approvals(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_post_approval_events(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostsApprovalsEventsResponse:
        """Returns the ``post_approval_events`` rows (``submitted``, ``approved``, ``rejected``, ``returned_to_draft``,
        ``commented``) for one post, oldest first.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Approval event timeline

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_post_approval_events(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PostApprovalsWithRawResponse:
        return self._with_raw_response


class AsyncPostApprovals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPostApprovalsWithRawResponse(client, server, auth)

    async def action_post_approval(
        self,
        idempotency_key: str,
        body: PostApprovalActionRequest | PostApprovalActionRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostsApprovalsResponseActionPostApproval:
        """Owner / admin / designated approver only. ``action`` is ``approve`` or ``reject``; ``comment`` is optional
        for both. Bulk variants accept ``post_ids`` (array) for queue-clearing. Rejecting returns the post to its author
        as an editable draft: ``approval_status`` becomes ``rejected`` with the comment as ``rejection_reason``, the
        post keeps its schedule but never publishes until it is resubmitted and approved. (Before October 2026 a
        rejected post was also canceled.)

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Action recorded

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.action_post_approval(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_pending_approvals(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PostsApprovalsResponse:
        """Returns posts with ``approval_status = pending`` plus the viewer's role + canReview flag so the caller can
        render approve/reject controls only when appropriate.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pending approvals

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_pending_approvals(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_post_approval_events(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostsApprovalsEventsResponse:
        """Returns the ``post_approval_events`` rows (``submitted``, ``approved``, ``rejected``, ``returned_to_draft``,
        ``commented``) for one post, oldest first.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Approval event timeline

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_post_approval_events(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPostApprovalsWithRawResponse:
        return self._with_raw_response


class PostApprovalsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def action_post_approval(
        self,
        idempotency_key: str,
        body: PostApprovalActionRequest | PostApprovalActionRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsApprovalsResponseActionPostApproval, RawError]:
        """Owner / admin / designated approver only. ``action`` is ``approve`` or ``reject``; ``comment`` is optional
        for both. Bulk variants accept ``post_ids`` (array) for queue-clearing. Rejecting returns the post to its author
        as an editable draft: ``approval_status`` becomes ``rejected`` with the comment as ``rejection_reason``, the
        post keeps its schedule but never publishes until it is resubmitted and approved. (Before October 2026 a
        rejected post was also canceled.)

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts/approvals"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[PostApprovalActionRequest | PostApprovalActionRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostsApprovalsResponseActionPostApproval],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_pending_approvals(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PostsApprovalsResponse, RawError]:
        """Returns posts with ``approval_status = pending`` plus the viewer's role + canReview flag so the caller can
        render approve/reject controls only when appropriate.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/approvals"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostsApprovalsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_post_approval_events(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsApprovalsEventsResponse, RawError]:
        """Returns the ``post_approval_events`` rows (``submitted``, ``approved``, ``rejected``, ``returned_to_draft``,
        ``commented``) for one post, oldest first.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/approvals/{id}/events"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostsApprovalsEventsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncPostApprovalsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def action_post_approval(
        self,
        idempotency_key: str,
        body: PostApprovalActionRequest | PostApprovalActionRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsApprovalsResponseActionPostApproval, RawError]:
        """Owner / admin / designated approver only. ``action`` is ``approve`` or ``reject``; ``comment`` is optional
        for both. Bulk variants accept ``post_ids`` (array) for queue-clearing. Rejecting returns the post to its author
        as an editable draft: ``approval_status`` becomes ``rejected`` with the comment as ``rejection_reason``, the
        post keeps its schedule but never publishes until it is resubmitted and approved. (Before October 2026 a
        rejected post was also canceled.)

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts/approvals"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[PostApprovalActionRequest | PostApprovalActionRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostsApprovalsResponseActionPostApproval],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_pending_approvals(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PostsApprovalsResponse, RawError]:
        """Returns posts with ``approval_status = pending`` plus the viewer's role + canReview flag so the caller can
        render approve/reject controls only when appropriate.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/approvals"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostsApprovalsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_post_approval_events(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsApprovalsEventsResponse, RawError]:
        """Returns the ``post_approval_events`` rows (``submitted``, ``approved``, ``rejected``, ``returned_to_draft``,
        ``commented``) for one post, oldest first.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/approvals/{id}/events"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostsApprovalsEventsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
