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
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.action_approval_batch_error import ActionApprovalBatchErrorBody, action_approval_batch_error_mapper
from ..errors.action_approval_items_error import ActionApprovalItemsErrorBody, action_approval_items_error_mapper
from ..errors.get_approval_error import GetApprovalErrorBody, get_approval_error_mapper
from ..errors.list_approvals_error import ListApprovalsErrorBody, list_approvals_error_mapper
from ..models.usage_envelope import UsageEnvelope
from ..server.server import Server


class Approvals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApprovalsWithRawResponse(client, server, auth)

    def action_approval_batch(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Apply one review action to an entire batch of generated content by id, set in body.action: approve_all,
        reject_all, reset_all, or schedule_all. schedule_all requires schedule_time; approve_all with schedule_time also
        schedules the posts, which then publish at that time. Acts on generated-content batches;
        aidelly_action_post_approval acts on individual posts in Team Approvals. Returns the batch action result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.action_approval_batch(id_, idempotency_key, body, request_options=request_options)
        )

    def action_approval_items(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Apply a review action to selected generated-content items by content_ids: approve, reject, reschedule, edit,
        or edit_approve. Changes stored review decisions or content text; approving can schedule posts for publishing,
        and rescheduling changes an item's suggested posting time. Returns the action result and processed item count.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.action_approval_items(idempotency_key, body, request_options=request_options)
        )

    def get_approval(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> UsageEnvelope:
        """Read one content approval batch by id, including its generated content and review status. Read-only. It does
        not approve, reject, or schedule content.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.get_approval(id_, request_options=request_options))

    def list_approvals(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """List content approval batches for workspace_id. Use status=pending for pending work and page/limit for
        pagination (maximum 50). Summary status and content counts describe the current page; pagination.total describes
        all matching batches. Separate from aidelly_list_pending_approvals (post sign-off). Reading does not approve
        content.

        Args:
            status: Comma-separated approval statuses; use pending for work awaiting review.
            page: Value sent with the request.
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_approvals(
                status=status, page=page, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ApprovalsWithRawResponse:
        return self._with_raw_response


class AsyncApprovals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApprovalsWithRawResponse(client, server, auth)

    async def action_approval_batch(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Apply one review action to an entire batch of generated content by id, set in body.action: approve_all,
        reject_all, reset_all, or schedule_all. schedule_all requires schedule_time; approve_all with schedule_time also
        schedules the posts, which then publish at that time. Acts on generated-content batches;
        aidelly_action_post_approval acts on individual posts in Team Approvals. Returns the batch action result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.action_approval_batch(
                id_, idempotency_key, body, request_options=request_options
            ),
        )

    async def action_approval_items(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Apply a review action to selected generated-content items by content_ids: approve, reject, reschedule, edit,
        or edit_approve. Changes stored review decisions or content text; approving can schedule posts for publishing,
        and rescheduling changes an item's suggested posting time. Returns the action result and processed item count.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.action_approval_items(idempotency_key, body, request_options=request_options)
        )

    async def get_approval(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Read one content approval batch by id, including its generated content and review status. Read-only. It does
        not approve, reject, or schedule content.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.get_approval(id_, request_options=request_options))

    async def list_approvals(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """List content approval batches for workspace_id. Use status=pending for pending work and page/limit for
        pagination (maximum 50). Summary status and content counts describe the current page; pagination.total describes
        all matching batches. Separate from aidelly_list_pending_approvals (post sign-off). Reading does not approve
        content.

        Args:
            status: Comma-separated approval statuses; use pending for work awaiting review.
            page: Value sent with the request.
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_approvals(
                status=status, page=page, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApprovalsWithRawResponse:
        return self._with_raw_response


class ApprovalsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def action_approval_batch(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ActionApprovalBatchErrorBody]:
        """Apply one review action to an entire batch of generated content by id, set in body.action: approve_all,
        reject_all, reset_all, or schedule_all. schedule_all requires schedule_time; approve_all with schedule_time also
        schedules the posts, which then publish at that time. Acts on generated-content batches;
        aidelly_action_post_approval acts on individual posts in Team Approvals. Returns the batch action result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/approvals/{id}/action"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=action_approval_batch_error_mapper,
            request_options=request_options,
        )

    def action_approval_items(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ActionApprovalItemsErrorBody]:
        """Apply a review action to selected generated-content items by content_ids: approve, reject, reschedule, edit,
        or edit_approve. Changes stored review decisions or content text; approving can schedule posts for publishing,
        and rescheduling changes an item's suggested posting time. Returns the action result and processed item count.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/approvals/items/action"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=action_approval_items_error_mapper,
            request_options=request_options,
        )

    def get_approval(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, GetApprovalErrorBody]:
        """Read one content approval batch by id, including its generated content and review status. Read-only. It does
        not approve, reject, or schedule content.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/approvals/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=get_approval_error_mapper,
            request_options=request_options,
        )

    def list_approvals(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListApprovalsErrorBody]:
        """List content approval batches for workspace_id. Use status=pending for pending work and page/limit for
        pagination (maximum 50). Summary status and content counts describe the current page; pagination.total describes
        all matching batches. Separate from aidelly_list_pending_approvals (post sign-off). Reading does not approve
        content.

        Args:
            status: Comma-separated approval statuses; use pending for work awaiting review.
            page: Value sent with the request.
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/approvals"),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_approvals_error_mapper,
            request_options=request_options,
        )


class AsyncApprovalsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def action_approval_batch(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ActionApprovalBatchErrorBody]:
        """Apply one review action to an entire batch of generated content by id, set in body.action: approve_all,
        reject_all, reset_all, or schedule_all. schedule_all requires schedule_time; approve_all with schedule_time also
        schedules the posts, which then publish at that time. Acts on generated-content batches;
        aidelly_action_post_approval acts on individual posts in Team Approvals. Returns the batch action result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/approvals/{id}/action"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=action_approval_batch_error_mapper,
            request_options=request_options,
        )

    async def action_approval_items(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ActionApprovalItemsErrorBody]:
        """Apply a review action to selected generated-content items by content_ids: approve, reject, reschedule, edit,
        or edit_approve. Changes stored review decisions or content text; approving can schedule posts for publishing,
        and rescheduling changes an item's suggested posting time. Returns the action result and processed item count.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/approvals/items/action"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=action_approval_items_error_mapper,
            request_options=request_options,
        )

    async def get_approval(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, GetApprovalErrorBody]:
        """Read one content approval batch by id, including its generated content and review status. Read-only. It does
        not approve, reject, or schedule content.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/approvals/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=get_approval_error_mapper,
            request_options=request_options,
        )

    async def list_approvals(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListApprovalsErrorBody]:
        """List content approval batches for workspace_id. Use status=pending for pending work and page/limit for
        pagination (maximum 50). Summary status and content counts describe the current page; pagination.total describes
        all matching batches. Separate from aidelly_list_pending_approvals (post sign-off). Reading does not approve
        content.

        Args:
            status: Comma-separated approval statuses; use pending for work awaiting review.
            page: Value sent with the request.
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/approvals"),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_approvals_error_mapper,
            request_options=request_options,
        )
