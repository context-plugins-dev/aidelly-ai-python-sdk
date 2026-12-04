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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.cancel_scheduled_post_error import CancelScheduledPostErrorBody, cancel_scheduled_post_error_mapper
from ..errors.create_scheduled_post_error import CreateScheduledPostErrorBody, create_scheduled_post_error_mapper
from ..errors.get_scheduled_post_error import GetScheduledPostErrorBody, get_scheduled_post_error_mapper
from ..models.create_scheduled_post_request import CreateScheduledPostRequest, CreateScheduledPostRequestDict
from ..models.enums.platform import PlatformOrStr
from ..models.enums.post_status import PostStatusOrStr
from ..models.post_list_envelope import PostListEnvelope
from ..models.scheduled_posts_response import ScheduledPostsResponse
from ..models.scheduled_posts_response_cancel_scheduled_post import ScheduledPostsResponseCancelScheduledPost
from ..models.scheduled_posts_response_update_scheduled_post import ScheduledPostsResponseUpdateScheduledPost
from ..models.update_scheduled_post_request import UpdateScheduledPostRequest, UpdateScheduledPostRequestDict
from ..server.server import Server


class ScheduledPosts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScheduledPostsWithRawResponse(client, server, auth)

    def cancel_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponseCancelScheduledPost:
        """Cancel a scheduled calendar post in the workspace and its pending auto-recycle entries (reposts and reshares
        waiting on it). Statuses become canceled and the records are kept. Requires a workspace-scoped key or
        workspace_id. aidelly_cancel_post cancels only the single post. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Cancelled

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_scheduled_post(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def create_scheduled_post(
        self,
        idempotency_key: str,
        body: CreateScheduledPostRequest | CreateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponse:
        """Public API preview. Accepts ``recycle`` array (up to 3 reposts and 3 reshares) for compose-time auto-recycle
        (#847). When the workspace has Team Approvals on and the caller is a member, the post lands in ``approval_status
        = pending`` instead of publishing immediately. Bare media-library UUIDs in ``payload.media`` are resolved within
        the selected workspace before the post is stored.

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
            Scheduled post created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) Content
                validation or publishing failed ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_scheduled_post(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def get_scheduled_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponse:
        """Read one scheduled post, including its recycle plan and approval state. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scheduled post detail

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.get_scheduled_post(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_scheduled_posts(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        status: PostStatusOrStr | None = None,
        platform: PlatformOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostListEnvelope:
        """Public API preview. Surfaces every scheduled_post including compose-time recycle entries (#847) and approval
        state (#788).

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            status: Value sent with the request.
            platform: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scheduled post list

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_scheduled_posts(
                from_=from_,
                to=to,
                status=status,
                platform=platform,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def update_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: UpdateScheduledPostRequest | UpdateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponseUpdateScheduledPost:
        """Update the caption, schedule, or recycle plan of a scheduled post. Overwrites the supplied fields; a new time
        changes when the post publishes. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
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
            Updated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_scheduled_post(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ScheduledPostsWithRawResponse:
        return self._with_raw_response


class AsyncScheduledPosts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScheduledPostsWithRawResponse(client, server, auth)

    async def cancel_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponseCancelScheduledPost:
        """Cancel a scheduled calendar post in the workspace and its pending auto-recycle entries (reposts and reshares
        waiting on it). Statuses become canceled and the records are kept. Requires a workspace-scoped key or
        workspace_id. aidelly_cancel_post cancels only the single post. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Cancelled

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_scheduled_post(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def create_scheduled_post(
        self,
        idempotency_key: str,
        body: CreateScheduledPostRequest | CreateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponse:
        """Public API preview. Accepts ``recycle`` array (up to 3 reposts and 3 reshares) for compose-time auto-recycle
        (#847). When the workspace has Team Approvals on and the caller is a member, the post lands in ``approval_status
        = pending`` instead of publishing immediately. Bare media-library UUIDs in ``payload.media`` are resolved within
        the selected workspace before the post is stored.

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
            Scheduled post created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) Content
                validation or publishing failed ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_scheduled_post(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def get_scheduled_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponse:
        """Read one scheduled post, including its recycle plan and approval state. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scheduled post detail

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.get_scheduled_post(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_scheduled_posts(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        status: PostStatusOrStr | None = None,
        platform: PlatformOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostListEnvelope:
        """Public API preview. Surfaces every scheduled_post including compose-time recycle entries (#847) and approval
        state (#788).

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            status: Value sent with the request.
            platform: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scheduled post list

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_scheduled_posts(
                from_=from_,
                to=to,
                status=status,
                platform=platform,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def update_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: UpdateScheduledPostRequest | UpdateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ScheduledPostsResponseUpdateScheduledPost:
        """Update the caption, schedule, or recycle plan of a scheduled post. Overwrites the supplied fields; a new time
        changes when the post publishes. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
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
            Updated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_scheduled_post(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncScheduledPostsWithRawResponse:
        return self._with_raw_response


class ScheduledPostsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponseCancelScheduledPost, CancelScheduledPostErrorBody]:
        """Cancel a scheduled calendar post in the workspace and its pending auto-recycle entries (reposts and reshares
        waiting on it). Statuses become canceled and the records are kept. Requires a workspace-scoped key or
        workspace_id. aidelly_cancel_post cancels only the single post. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/scheduled-posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ScheduledPostsResponseCancelScheduledPost],
            error_mapper=cancel_scheduled_post_error_mapper,
            request_options=request_options,
        )

    def create_scheduled_post(
        self,
        idempotency_key: str,
        body: CreateScheduledPostRequest | CreateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponse, CreateScheduledPostErrorBody]:
        """Public API preview. Accepts ``recycle`` array (up to 3 reposts and 3 reshares) for compose-time auto-recycle
        (#847). When the workspace has Team Approvals on and the caller is a member, the post lands in ``approval_status
        = pending`` instead of publishing immediately. Bare media-library UUIDs in ``payload.media`` are resolved within
        the selected workspace before the post is stored.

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
            url_template=self._server.default("/scheduled-posts"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[CreateScheduledPostRequest | CreateScheduledPostRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ScheduledPostsResponse],
            error_mapper=create_scheduled_post_error_mapper,
            request_options=request_options,
        )

    def get_scheduled_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponse, GetScheduledPostErrorBody]:
        """Read one scheduled post, including its recycle plan and approval state. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scheduled-posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ScheduledPostsResponse],
            error_mapper=get_scheduled_post_error_mapper,
            request_options=request_options,
        )

    def list_scheduled_posts(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        status: PostStatusOrStr | None = None,
        platform: PlatformOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostListEnvelope, RawError]:
        """Public API preview. Surfaces every scheduled_post including compose-time recycle entries (#847) and approval
        state (#788).

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            status: Value sent with the request.
            platform: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scheduled-posts"),
            query_params=[
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[PostStatusOrStr | None]("status", status),
                param[PlatformOrStr | None]("platform", platform),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostListEnvelope],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: UpdateScheduledPostRequest | UpdateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponseUpdateScheduledPost, RawError]:
        """Update the caption, schedule, or recycle plan of a scheduled post. Overwrites the supplied fields; a new time
        changes when the post publishes. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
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
            http_method="PATCH",
            url_template=self._server.default("/scheduled-posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[UpdateScheduledPostRequest | UpdateScheduledPostRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ScheduledPostsResponseUpdateScheduledPost],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncScheduledPostsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponseCancelScheduledPost, CancelScheduledPostErrorBody]:
        """Cancel a scheduled calendar post in the workspace and its pending auto-recycle entries (reposts and reshares
        waiting on it). Statuses become canceled and the records are kept. Requires a workspace-scoped key or
        workspace_id. aidelly_cancel_post cancels only the single post. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/scheduled-posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ScheduledPostsResponseCancelScheduledPost],
            error_mapper=cancel_scheduled_post_error_mapper,
            request_options=request_options,
        )

    async def create_scheduled_post(
        self,
        idempotency_key: str,
        body: CreateScheduledPostRequest | CreateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponse, CreateScheduledPostErrorBody]:
        """Public API preview. Accepts ``recycle`` array (up to 3 reposts and 3 reshares) for compose-time auto-recycle
        (#847). When the workspace has Team Approvals on and the caller is a member, the post lands in ``approval_status
        = pending`` instead of publishing immediately. Bare media-library UUIDs in ``payload.media`` are resolved within
        the selected workspace before the post is stored.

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
            url_template=self._server.default("/scheduled-posts"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[CreateScheduledPostRequest | CreateScheduledPostRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ScheduledPostsResponse],
            error_mapper=create_scheduled_post_error_mapper,
            request_options=request_options,
        )

    async def get_scheduled_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponse, GetScheduledPostErrorBody]:
        """Read one scheduled post, including its recycle plan and approval state. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scheduled-posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ScheduledPostsResponse],
            error_mapper=get_scheduled_post_error_mapper,
            request_options=request_options,
        )

    async def list_scheduled_posts(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        status: PostStatusOrStr | None = None,
        platform: PlatformOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostListEnvelope, RawError]:
        """Public API preview. Surfaces every scheduled_post including compose-time recycle entries (#847) and approval
        state (#788).

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            status: Value sent with the request.
            platform: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scheduled-posts"),
            query_params=[
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[PostStatusOrStr | None]("status", status),
                param[PlatformOrStr | None]("platform", platform),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostListEnvelope],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_scheduled_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: UpdateScheduledPostRequest | UpdateScheduledPostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ScheduledPostsResponseUpdateScheduledPost, RawError]:
        """Update the caption, schedule, or recycle plan of a scheduled post. Overwrites the supplied fields; a new time
        changes when the post publishes. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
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
            http_method="PATCH",
            url_template=self._server.default("/scheduled-posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[UpdateScheduledPostRequest | UpdateScheduledPostRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ScheduledPostsResponseUpdateScheduledPost],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
