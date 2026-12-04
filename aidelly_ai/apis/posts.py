from __future__ import annotations

from typing import Any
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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.bulk_create_posts_error import BulkCreatePostsErrorBody, bulk_create_posts_error_mapper
from ..errors.cancel_post_error import CancelPostErrorBody, cancel_post_error_mapper
from ..errors.create_post_comment_error import CreatePostCommentErrorBody, create_post_comment_error_mapper
from ..errors.create_post_error import CreatePostErrorBody, create_post_error_mapper
from ..errors.delete_post_comment_error import DeletePostCommentErrorBody, delete_post_comment_error_mapper
from ..errors.get_post_analytics_error import GetPostAnalyticsErrorBody, get_post_analytics_error_mapper
from ..errors.get_post_error import GetPostErrorBody, get_post_error_mapper
from ..errors.list_post_comments_error import ListPostCommentsErrorBody, list_post_comments_error_mapper
from ..errors.list_posts_error import ListPostsErrorBody, list_posts_error_mapper
from ..errors.update_post_comment_error import UpdatePostCommentErrorBody, update_post_comment_error_mapper
from ..errors.update_post_error import UpdatePostErrorBody, update_post_error_mapper
from ..models.bulk_posts_envelope import BulkPostsEnvelope
from ..models.comment_envelope import CommentEnvelope
from ..models.comment_list_envelope import CommentListEnvelope
from ..models.create_post_request import CreatePostRequest, CreatePostRequestDict
from ..models.enums.granularity import GranularityOrStr
from ..models.enums.platform import PlatformOrStr
from ..models.enums.post_status import PostStatusOrStr
from ..models.post_envelope import PostEnvelope
from ..models.post_list_envelope import PostListEnvelope
from ..models.posts_analytics_response import PostsAnalyticsResponse
from ..models.posts_bulk_request import PostsBulkRequest, PostsBulkRequestDict
from ..models.posts_comments_request import PostsCommentsRequest, PostsCommentsRequestDict
from ..models.posts_comments_request_update_post_comment import (
    PostsCommentsRequestUpdatePostComment,
    PostsCommentsRequestUpdatePostCommentDict,
)
from ..models.posts_comments_response import PostsCommentsResponse
from ..server.server import Server


class Posts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PostsWithRawResponse(client, server, auth)

    def bulk_create_posts(
        self,
        idempotency_key: str,
        body: PostsBulkRequest | PostsBulkRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BulkPostsEnvelope:
        """Creates up to 50 posts in a single request. Each item takes the same shape as ``POST /posts``.

        Returns ``201`` when every item was accepted and ``207`` when some failed. In both cases the body carries a
        ``results`` array with one entry per input post, in request order, each with an ``index`` and either the created
        post or an error — inspect it rather than assuming the whole batch succeeded.

        As with ``POST /posts``, acceptance is not delivery: poll ``GET /posts/{id}`` for each created post.

        Limits: the rate limit is charged **per post, not per request**, so a 20-post batch costs 20 write units. This
        endpoint saves round trips, not quota. If the batch would exceed your daily scheduling limit it is rejected with
        ``429`` before any post is created, so no partial run is left behind.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Every post was accepted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                exceeded allowed request throughput ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.bulk_create_posts(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def cancel_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Cancel one post so it does not publish: its status becomes canceled and the record is kept. Posts that are
        already completed, failed, or canceled are rejected with 409. Pending auto-recycle entries for the post are left
        as they are; aidelly_cancel_scheduled_post also cancels those. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Canceled

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_post(
                id_,
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def create_post(
        self,
        idempotency_key: str,
        body: CreatePostRequest | CreatePostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Accepts a post for asynchronous immediate publishing or future scheduling. A ``201`` response confirms queue
        acceptance, not delivery to the provider. Poll ``GET /posts/{id}`` and only treat ``status: completed`` with a
        non-null ``provider_post_id`` as confirmed publication. When the workspace has Team Approvals enabled
        (``require_member_approval`` or designated approvers), gated callers receive ``mode: pending_approval`` and the
        post is held with ``approval_status: pending`` until an approver signs off via ``POST /posts/approvals``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post accepted for asynchronous processing

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict Content validation or publishing failed API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.create_post(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def create_post_comment(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PostsCommentsRequest | PostsCommentsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CommentEnvelope:
        """Create a comment on a post. Text body is required; @mention parsing is automatic. Replies require
        parent_comment_id pointing to the root comment.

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
            Comment created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.create_post_comment(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def delete_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostsCommentsResponse:
        """Soft delete a comment. Only the author or workspace owner can delete comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Comment deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.delete_post_comment(
                id_,
                comment_id,
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def get_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Get one post by its UUID. Delivery is confirmed only when status is completed and provider_post_id is
        non-null. A failed status includes error_code and error.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post detail

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_post(
                id_,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def get_post_analytics(
        self,
        id_: UUID,
        *,
        granularity: GranularityOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostsAnalyticsResponse:
        """Retrieves analytics metrics for a post including views, impressions, likes, comments, shares, and saves from
        the platform. Metrics are available only for published posts with a provider_post_id.

        Args:
            id_: Value sent with the request.
            granularity: Value sent with the request.
            from_: Start date for daily series (requires granularity=daily)
            to: End date for daily series (requires granularity=daily)
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post analytics metrics

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_post_analytics(
                id_,
                granularity=granularity,
                from_=from_,
                to=to,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def list_post_comments(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CommentListEnvelope:
        """List comments on a post with cursor pagination. Comments are threaded; replies are returned alongside root
        comments.

        Args:
            id_: Value sent with the request.
            limit: Page size (1-100, default 50)
            cursor: Opaque cursor from a previous response's ``next_cursor``
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Comments list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.list_post_comments(
                id_,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def list_posts(
        self,
        *,
        platform: PlatformOrStr | None = None,
        status: PostStatusOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostListEnvelope:
        """List posts with optional platform, status, and date-range filters.

        Args:
            platform: Value sent with the request.
            status: Value sent with the request.
            from_: Value sent with the request.
            to: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Posts list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_posts(
                platform=platform,
                status=status,
                from_=from_,
                to=to,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def update_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Update an existing mutable scheduled post by id. Supply changed content, scheduled_at, timezone, or metadata
        in body. Overwrites those fields and re-enqueues publication unless approval is required; completed posts cannot
        be edited. Returns the updated post. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.update_post(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def update_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        body: PostsCommentsRequestUpdatePostComment | PostsCommentsRequestUpdatePostCommentDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CommentEnvelope:
        """Edit a comment's text. Only the author can edit their own comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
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
            Comment updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            self._with_raw_response.update_post_comment(
                id_,
                comment_id,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PostsWithRawResponse:
        return self._with_raw_response


class AsyncPosts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPostsWithRawResponse(client, server, auth)

    async def bulk_create_posts(
        self,
        idempotency_key: str,
        body: PostsBulkRequest | PostsBulkRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BulkPostsEnvelope:
        """Creates up to 50 posts in a single request. Each item takes the same shape as ``POST /posts``.

        Returns ``201`` when every item was accepted and ``207`` when some failed. In both cases the body carries a
        ``results`` array with one entry per input post, in request order, each with an ``index`` and either the created
        post or an error — inspect it rather than assuming the whole batch succeeded.

        As with ``POST /posts``, acceptance is not delivery: poll ``GET /posts/{id}`` for each created post.

        Limits: the rate limit is charged **per post, not per request**, so a 20-post batch costs 20 write units. This
        endpoint saves round trips, not quota. If the batch would exceed your daily scheduling limit it is rejected with
        ``429`` before any post is created, so no partial run is left behind.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Every post was accepted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                exceeded allowed request throughput ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_create_posts(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def cancel_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Cancel one post so it does not publish: its status becomes canceled and the record is kept. Posts that are
        already completed, failed, or canceled are rejected with 409. Pending auto-recycle entries for the post are left
        as they are; aidelly_cancel_scheduled_post also cancels those. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Canceled

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_post(
                id_,
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def create_post(
        self,
        idempotency_key: str,
        body: CreatePostRequest | CreatePostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Accepts a post for asynchronous immediate publishing or future scheduling. A ``201`` response confirms queue
        acceptance, not delivery to the provider. Poll ``GET /posts/{id}`` and only treat ``status: completed`` with a
        non-null ``provider_post_id`` as confirmed publication. When the workspace has Team Approvals enabled
        (``require_member_approval`` or designated approvers), gated callers receive ``mode: pending_approval`` and the
        post is held with ``approval_status: pending`` until an approver signs off via ``POST /posts/approvals``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post accepted for asynchronous processing

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict Content validation or publishing failed API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.create_post(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def create_post_comment(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PostsCommentsRequest | PostsCommentsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CommentEnvelope:
        """Create a comment on a post. Text body is required; @mention parsing is automatic. Replies require
        parent_comment_id pointing to the root comment.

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
            Comment created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.create_post_comment(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def delete_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostsCommentsResponse:
        """Soft delete a comment. Only the author or workspace owner can delete comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Comment deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_post_comment(
                id_,
                comment_id,
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def get_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Get one post by its UUID. Delivery is confirmed only when status is completed and provider_post_id is
        non-null. A failed status includes error_code and error.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post detail

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_post(
                id_,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def get_post_analytics(
        self,
        id_: UUID,
        *,
        granularity: GranularityOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostsAnalyticsResponse:
        """Retrieves analytics metrics for a post including views, impressions, likes, comments, shares, and saves from
        the platform. Metrics are available only for published posts with a provider_post_id.

        Args:
            id_: Value sent with the request.
            granularity: Value sent with the request.
            from_: Start date for daily series (requires granularity=daily)
            to: End date for daily series (requires granularity=daily)
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post analytics metrics

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_post_analytics(
                id_,
                granularity=granularity,
                from_=from_,
                to=to,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def list_post_comments(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CommentListEnvelope:
        """List comments on a post with cursor pagination. Comments are threaded; replies are returned alongside root
        comments.

        Args:
            id_: Value sent with the request.
            limit: Page size (1-100, default 50)
            cursor: Opaque cursor from a previous response's ``next_cursor``
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Comments list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.list_post_comments(
                id_,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def list_posts(
        self,
        *,
        platform: PlatformOrStr | None = None,
        status: PostStatusOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostListEnvelope:
        """List posts with optional platform, status, and date-range filters.

        Args:
            platform: Value sent with the request.
            status: Value sent with the request.
            from_: Value sent with the request.
            to: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Posts list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_posts(
                platform=platform,
                status=status,
                from_=from_,
                to=to,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def update_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostEnvelope:
        """Update an existing mutable scheduled post by id. Supply changed content, scheduled_at, timezone, or metadata
        in body. Overwrites those fields and re-enqueues publication unless approval is required; completed posts cannot
        be edited. Returns the updated post. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Post response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.update_post(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def update_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        body: PostsCommentsRequestUpdatePostComment | PostsCommentsRequestUpdatePostCommentDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CommentEnvelope:
        """Edit a comment's text. Only the author can edit their own comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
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
            Comment updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelopeAidellyPublicPostsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.update_post_comment(
                id_,
                comment_id,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPostsWithRawResponse:
        return self._with_raw_response


class PostsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def bulk_create_posts(
        self,
        idempotency_key: str,
        body: PostsBulkRequest | PostsBulkRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BulkPostsEnvelope, BulkCreatePostsErrorBody]:
        """Creates up to 50 posts in a single request. Each item takes the same shape as ``POST /posts``.

        Returns ``201`` when every item was accepted and ``207`` when some failed. In both cases the body carries a
        ``results`` array with one entry per input post, in request order, each with an ``index`` and either the created
        post or an error — inspect it rather than assuming the whole batch succeeded.

        As with ``POST /posts``, acceptance is not delivery: poll ``GET /posts/{id}`` for each created post.

        Limits: the rate limit is charged **per post, not per request**, so a 20-post batch costs 20 write units. This
        endpoint saves round trips, not quota. If the batch would exceed your daily scheduling limit it is rejected with
        ``429`` before any post is created, so no partial run is left behind.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts/bulk"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[PostsBulkRequest | PostsBulkRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[BulkPostsEnvelope],
            error_mapper=bulk_create_posts_error_mapper,
            request_options=request_options,
        )

    def cancel_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, CancelPostErrorBody]:
        """Cancel one post so it does not publish: its status becomes canceled and the record is kept. Posts that are
        already completed, failed, or canceled are rejected with 409. Pending auto-recycle entries for the post are left
        as they are; aidelly_cancel_scheduled_post also cancels those. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts/{id}/cancel"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostEnvelope],
            error_mapper=cancel_post_error_mapper,
            request_options=request_options,
        )

    def create_post(
        self,
        idempotency_key: str,
        body: CreatePostRequest | CreatePostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, CreatePostErrorBody]:
        """Accepts a post for asynchronous immediate publishing or future scheduling. A ``201`` response confirms queue
        acceptance, not delivery to the provider. Poll ``GET /posts/{id}`` and only treat ``status: completed`` with a
        non-null ``provider_post_id`` as confirmed publication. When the workspace has Team Approvals enabled
        (``require_member_approval`` or designated approvers), gated callers receive ``mode: pending_approval`` and the
        post is held with ``approval_status: pending`` until an approver signs off via ``POST /posts/approvals``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[CreatePostRequest | CreatePostRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostEnvelope],
            error_mapper=create_post_error_mapper,
            request_options=request_options,
        )

    def create_post_comment(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PostsCommentsRequest | PostsCommentsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CommentEnvelope, CreatePostCommentErrorBody]:
        """Create a comment on a post. Text body is required; @mention parsing is automatic. Replies require
        parent_comment_id pointing to the root comment.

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
            http_method="POST",
            url_template=self._server.default("/posts/{id}/comments"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[PostsCommentsRequest | PostsCommentsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[CommentEnvelope],
            error_mapper=create_post_comment_error_mapper,
            request_options=request_options,
        )

    def delete_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsCommentsResponse, DeletePostCommentErrorBody]:
        """Soft delete a comment. Only the author or workspace owner can delete comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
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
            url_template=self._server.default("/posts/{id}/comments/{commentId}"),
            path_params=[param[UUID]("id", id_), param[UUID]("commentId", comment_id)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostsCommentsResponse],
            error_mapper=delete_post_comment_error_mapper,
            request_options=request_options,
        )

    def get_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, GetPostErrorBody]:
        """Get one post by its UUID. Delivery is confirmed only when status is completed and provider_post_id is
        non-null. A failed status includes error_code and error.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostEnvelope],
            error_mapper=get_post_error_mapper,
            request_options=request_options,
        )

    def get_post_analytics(
        self,
        id_: UUID,
        *,
        granularity: GranularityOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsAnalyticsResponse, GetPostAnalyticsErrorBody]:
        """Retrieves analytics metrics for a post including views, impressions, likes, comments, shares, and saves from
        the platform. Metrics are available only for published posts with a provider_post_id.

        Args:
            id_: Value sent with the request.
            granularity: Value sent with the request.
            from_: Start date for daily series (requires granularity=daily)
            to: End date for daily series (requires granularity=daily)
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/{id}/analytics"),
            path_params=[param[UUID]("id", id_)],
            query_params=[
                param[GranularityOrStr | None]("granularity", granularity),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
            ],
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostsAnalyticsResponse],
            error_mapper=get_post_analytics_error_mapper,
            request_options=request_options,
        )

    def list_post_comments(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CommentListEnvelope, ListPostCommentsErrorBody]:
        """List comments on a post with cursor pagination. Comments are threaded; replies are returned alongside root
        comments.

        Args:
            id_: Value sent with the request.
            limit: Page size (1-100, default 50)
            cursor: Opaque cursor from a previous response's ``next_cursor``
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/{id}/comments"),
            path_params=[param[UUID]("id", id_)],
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[CommentListEnvelope],
            error_mapper=list_post_comments_error_mapper,
            request_options=request_options,
        )

    def list_posts(
        self,
        *,
        platform: PlatformOrStr | None = None,
        status: PostStatusOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostListEnvelope, ListPostsErrorBody]:
        """List posts with optional platform, status, and date-range filters.

        Args:
            platform: Value sent with the request.
            status: Value sent with the request.
            from_: Value sent with the request.
            to: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts"),
            query_params=[
                param[PlatformOrStr | None]("platform", platform),
                param[PostStatusOrStr | None]("status", status),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostListEnvelope],
            error_mapper=list_posts_error_mapper,
            request_options=request_options,
        )

    def update_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, UpdatePostErrorBody]:
        """Update an existing mutable scheduled post by id. Supply changed content, scheduled_at, timezone, or metadata
        in body. Overwrites those fields and re-enqueues publication unless approval is required; completed posts cannot
        be edited. Returns the updated post. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[PostEnvelope],
            error_mapper=update_post_error_mapper,
            request_options=request_options,
        )

    def update_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        body: PostsCommentsRequestUpdatePostComment | PostsCommentsRequestUpdatePostCommentDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CommentEnvelope, UpdatePostCommentErrorBody]:
        """Edit a comment's text. Only the author can edit their own comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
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
            url_template=self._server.default("/posts/{id}/comments/{commentId}"),
            path_params=[param[UUID]("id", id_), param[UUID]("commentId", comment_id)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[PostsCommentsRequestUpdatePostComment | PostsCommentsRequestUpdatePostCommentDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[CommentEnvelope],
            error_mapper=update_post_comment_error_mapper,
            request_options=request_options,
        )


class AsyncPostsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def bulk_create_posts(
        self,
        idempotency_key: str,
        body: PostsBulkRequest | PostsBulkRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BulkPostsEnvelope, BulkCreatePostsErrorBody]:
        """Creates up to 50 posts in a single request. Each item takes the same shape as ``POST /posts``.

        Returns ``201`` when every item was accepted and ``207`` when some failed. In both cases the body carries a
        ``results`` array with one entry per input post, in request order, each with an ``index`` and either the created
        post or an error — inspect it rather than assuming the whole batch succeeded.

        As with ``POST /posts``, acceptance is not delivery: poll ``GET /posts/{id}`` for each created post.

        Limits: the rate limit is charged **per post, not per request**, so a 20-post batch costs 20 write units. This
        endpoint saves round trips, not quota. If the batch would exceed your daily scheduling limit it is rejected with
        ``429`` before any post is created, so no partial run is left behind.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts/bulk"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[PostsBulkRequest | PostsBulkRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[BulkPostsEnvelope],
            error_mapper=bulk_create_posts_error_mapper,
            request_options=request_options,
        )

    async def cancel_post(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, CancelPostErrorBody]:
        """Cancel one post so it does not publish: its status becomes canceled and the record is kept. Posts that are
        already completed, failed, or canceled are rejected with 409. Pending auto-recycle entries for the post are left
        as they are; aidelly_cancel_scheduled_post also cancels those. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts/{id}/cancel"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostEnvelope],
            error_mapper=cancel_post_error_mapper,
            request_options=request_options,
        )

    async def create_post(
        self,
        idempotency_key: str,
        body: CreatePostRequest | CreatePostRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, CreatePostErrorBody]:
        """Accepts a post for asynchronous immediate publishing or future scheduling. A ``201`` response confirms queue
        acceptance, not delivery to the provider. Poll ``GET /posts/{id}`` and only treat ``status: completed`` with a
        non-null ``provider_post_id`` as confirmed publication. When the workspace has Team Approvals enabled
        (``require_member_approval`` or designated approvers), gated callers receive ``mode: pending_approval`` and the
        post is held with ``approval_status: pending`` until an approver signs off via ``POST /posts/approvals``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/posts"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[CreatePostRequest | CreatePostRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostEnvelope],
            error_mapper=create_post_error_mapper,
            request_options=request_options,
        )

    async def create_post_comment(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PostsCommentsRequest | PostsCommentsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CommentEnvelope, CreatePostCommentErrorBody]:
        """Create a comment on a post. Text body is required; @mention parsing is automatic. Replies require
        parent_comment_id pointing to the root comment.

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
            http_method="POST",
            url_template=self._server.default("/posts/{id}/comments"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[PostsCommentsRequest | PostsCommentsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[CommentEnvelope],
            error_mapper=create_post_comment_error_mapper,
            request_options=request_options,
        )

    async def delete_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsCommentsResponse, DeletePostCommentErrorBody]:
        """Soft delete a comment. Only the author or workspace owner can delete comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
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
            url_template=self._server.default("/posts/{id}/comments/{commentId}"),
            path_params=[param[UUID]("id", id_), param[UUID]("commentId", comment_id)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostsCommentsResponse],
            error_mapper=delete_post_comment_error_mapper,
            request_options=request_options,
        )

    async def get_post(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, GetPostErrorBody]:
        """Get one post by its UUID. Delivery is confirmed only when status is completed and provider_post_id is
        non-null. A failed status includes error_code and error.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostEnvelope],
            error_mapper=get_post_error_mapper,
            request_options=request_options,
        )

    async def get_post_analytics(
        self,
        id_: UUID,
        *,
        granularity: GranularityOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostsAnalyticsResponse, GetPostAnalyticsErrorBody]:
        """Retrieves analytics metrics for a post including views, impressions, likes, comments, shares, and saves from
        the platform. Metrics are available only for published posts with a provider_post_id.

        Args:
            id_: Value sent with the request.
            granularity: Value sent with the request.
            from_: Start date for daily series (requires granularity=daily)
            to: End date for daily series (requires granularity=daily)
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/{id}/analytics"),
            path_params=[param[UUID]("id", id_)],
            query_params=[
                param[GranularityOrStr | None]("granularity", granularity),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
            ],
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostsAnalyticsResponse],
            error_mapper=get_post_analytics_error_mapper,
            request_options=request_options,
        )

    async def list_post_comments(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CommentListEnvelope, ListPostCommentsErrorBody]:
        """List comments on a post with cursor pagination. Comments are threaded; replies are returned alongside root
        comments.

        Args:
            id_: Value sent with the request.
            limit: Page size (1-100, default 50)
            cursor: Opaque cursor from a previous response's ``next_cursor``
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts/{id}/comments"),
            path_params=[param[UUID]("id", id_)],
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[CommentListEnvelope],
            error_mapper=list_post_comments_error_mapper,
            request_options=request_options,
        )

    async def list_posts(
        self,
        *,
        platform: PlatformOrStr | None = None,
        status: PostStatusOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostListEnvelope, ListPostsErrorBody]:
        """List posts with optional platform, status, and date-range filters.

        Args:
            platform: Value sent with the request.
            status: Value sent with the request.
            from_: Value sent with the request.
            to: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/posts"),
            query_params=[
                param[PlatformOrStr | None]("platform", platform),
                param[PostStatusOrStr | None]("status", status),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostListEnvelope],
            error_mapper=list_posts_error_mapper,
            request_options=request_options,
        )

    async def update_post(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostEnvelope, UpdatePostErrorBody]:
        """Update an existing mutable scheduled post by id. Supply changed content, scheduled_at, timezone, or metadata
        in body. Overwrites those fields and re-enqueues publication unless approval is required; completed posts cannot
        be edited. Returns the updated post. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/posts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[PostEnvelope],
            error_mapper=update_post_error_mapper,
            request_options=request_options,
        )

    async def update_post_comment(
        self,
        id_: UUID,
        comment_id: UUID,
        idempotency_key: str,
        body: PostsCommentsRequestUpdatePostComment | PostsCommentsRequestUpdatePostCommentDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CommentEnvelope, UpdatePostCommentErrorBody]:
        """Edit a comment's text. Only the author can edit their own comments.

        Args:
            id_: Value sent with the request.
            comment_id: Value sent with the request.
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
            url_template=self._server.default("/posts/{id}/comments/{commentId}"),
            path_params=[param[UUID]("id", id_), param[UUID]("commentId", comment_id)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[PostsCommentsRequestUpdatePostComment | PostsCommentsRequestUpdatePostCommentDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[CommentEnvelope],
            error_mapper=update_post_comment_error_mapper,
            request_options=request_options,
        )
