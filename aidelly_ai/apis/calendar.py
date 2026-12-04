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
from ..errors.create_bulk_fill_job_error import CreateBulkFillJobErrorBody, create_bulk_fill_job_error_mapper
from ..errors.delete_calendar_event_error import DeleteCalendarEventErrorBody, delete_calendar_event_error_mapper
from ..errors.delete_calendar_share_link_error import (
    DeleteCalendarShareLinkErrorBody,
    delete_calendar_share_link_error_mapper,
)
from ..errors.get_bulk_fill_job_error import GetBulkFillJobErrorBody, get_bulk_fill_job_error_mapper
from ..errors.list_calendar_events_error import ListCalendarEventsErrorBody, list_calendar_events_error_mapper
from ..errors.update_calendar_event_error import UpdateCalendarEventErrorBody, update_calendar_event_error_mapper
from ..models.calendar_bulk_fill_request import CalendarBulkFillRequest, CalendarBulkFillRequestDict
from ..models.calendar_share_links_response import CalendarShareLinksResponse
from ..models.usage_envelope import UsageEnvelope
from ..server.server import Server


class Calendar:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CalendarWithRawResponse(client, server, auth)

    def create_bulk_fill_job(
        self,
        idempotency_key: str,
        body: CalendarBulkFillRequest | CalendarBulkFillRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Create an asynchronous job to schedule 1-200 supplied social posts in the selected workspace. Each post
        specifies its platform, caption, and scheduledAt time with an offset, plus its destination and optional media.
        This creates publishable scheduled content subject to workspace approval rules. Returns a job id;
        aidelly_get_bulk_fill_job reports progress and completion. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_bulk_fill_job(idempotency_key, body, request_options=request_options)
        )

    def delete_calendar_event(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Delete a calendar event by id from the selected workspace. Removes the stored event, or cancels the post when
        the calendar uses scheduled posts as its backing store. Returns the deletion result. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.delete_calendar_event(id_, idempotency_key, request_options=request_options)
        )

    def delete_calendar_share_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalendarShareLinksResponse:
        """Permanently deletes a calendar share link. The public ``/calendar/share/`` URL stops resolving immediately.

        The in-app surface only disables a link (``is_enabled = false``); this is the hard delete. Unknown ids and ids
        belonging to another workspace both return 404 — there is no distinct code for "exists but not yours".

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
            Calendar share link deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.delete_calendar_share_link(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def get_bulk_fill_job(self, job_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> UsageEnvelope:
        """Read the status of a previously created bulk calendar fill job by jobId. Returns job progress or completion
        status; a successful job creation response alone does not mean all posts were scheduled. Does not create or
        retry posts.

        Args:
            job_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(self._with_raw_response.get_bulk_fill_job(job_id, request_options=request_options))

    def list_calendar_events(
        self, *, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List content calendar events for the selected workspace, including timing, status, and content details. Use
        returned cursors to read additional pages. This only reads the calendar.

        Args:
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
        return unwrap(self._with_raw_response.list_calendar_events(cursor=cursor, request_options=request_options))

    def update_calendar_event(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Update an existing calendar event by id. Supply changed fields in body, such as scheduled_at, timezone,
        event_title, or scheduled_content_text. Overwrites stored event fields and can change when the content
        publishes; returns the updated event. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_calendar_event(id_, idempotency_key, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CalendarWithRawResponse:
        return self._with_raw_response


class AsyncCalendar:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCalendarWithRawResponse(client, server, auth)

    async def create_bulk_fill_job(
        self,
        idempotency_key: str,
        body: CalendarBulkFillRequest | CalendarBulkFillRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Create an asynchronous job to schedule 1-200 supplied social posts in the selected workspace. Each post
        specifies its platform, caption, and scheduledAt time with an offset, plus its destination and optional media.
        This creates publishable scheduled content subject to workspace approval rules. Returns a job id;
        aidelly_get_bulk_fill_job reports progress and completion. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_bulk_fill_job(idempotency_key, body, request_options=request_options)
        )

    async def delete_calendar_event(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Delete a calendar event by id from the selected workspace. Removes the stored event, or cancels the post when
        the calendar uses scheduled posts as its backing store. Returns the deletion result. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_calendar_event(id_, idempotency_key, request_options=request_options)
        )

    async def delete_calendar_share_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalendarShareLinksResponse:
        """Permanently deletes a calendar share link. The public ``/calendar/share/`` URL stops resolving immediately.

        The in-app surface only disables a link (``is_enabled = false``); this is the hard delete. Unknown ids and ids
        belonging to another workspace both return 404 — there is no distinct code for "exists but not yours".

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
            Calendar share link deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_calendar_share_link(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def get_bulk_fill_job(
        self, job_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Read the status of a previously created bulk calendar fill job by jobId. Returns job progress or completion
        status; a successful job creation response alone does not mean all posts were scheduled. Does not create or
        retry posts.

        Args:
            job_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(await self._with_raw_response.get_bulk_fill_job(job_id, request_options=request_options))

    async def list_calendar_events(
        self, *, cursor: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List content calendar events for the selected workspace, including timing, status, and content details. Use
        returned cursors to read additional pages. This only reads the calendar.

        Args:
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
            await self._with_raw_response.list_calendar_events(cursor=cursor, request_options=request_options)
        )

    async def update_calendar_event(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Update an existing calendar event by id. Supply changed fields in body, such as scheduled_at, timezone,
        event_title, or scheduled_content_text. Overwrites stored event fields and can change when the content
        publishes; returns the updated event. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_calendar_event(
                id_, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCalendarWithRawResponse:
        return self._with_raw_response


class CalendarWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_bulk_fill_job(
        self,
        idempotency_key: str,
        body: CalendarBulkFillRequest | CalendarBulkFillRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, CreateBulkFillJobErrorBody]:
        """Create an asynchronous job to schedule 1-200 supplied social posts in the selected workspace. Each post
        specifies its platform, caption, and scheduledAt time with an offset, plus its destination and optional media.
        This creates publishable scheduled content subject to workspace approval rules. Returns a job id;
        aidelly_get_bulk_fill_job reports progress and completion. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
            url_template=self._server.default("/calendar/bulk-fill"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[CalendarBulkFillRequest | CalendarBulkFillRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=create_bulk_fill_job_error_mapper,
            request_options=request_options,
        )

    def delete_calendar_event(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DeleteCalendarEventErrorBody]:
        """Delete a calendar event by id from the selected workspace. Removes the stored event, or cancels the post when
        the calendar uses scheduled posts as its backing store. Returns the deletion result. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/calendar/events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=delete_calendar_event_error_mapper,
            request_options=request_options,
        )

    def delete_calendar_share_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarShareLinksResponse, DeleteCalendarShareLinkErrorBody]:
        """Permanently deletes a calendar share link. The public ``/calendar/share/`` URL stops resolving immediately.

        The in-app surface only disables a link (``is_enabled = false``); this is the hard delete. Unknown ids and ids
        belonging to another workspace both return 404 — there is no distinct code for "exists but not yours".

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
            url_template=self._server.default("/calendar/share-links/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[CalendarShareLinksResponse],
            error_mapper=delete_calendar_share_link_error_mapper,
            request_options=request_options,
        )

    def get_bulk_fill_job(
        self, job_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, GetBulkFillJobErrorBody]:
        """Read the status of a previously created bulk calendar fill job by jobId. Returns job progress or completion
        status; a successful job creation response alone does not mean all posts were scheduled. Does not create or
        retry posts.

        Args:
            job_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendar/bulk-fill/{jobId}"),
            path_params=[param[UUID]("jobId", job_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=get_bulk_fill_job_error_mapper,
            request_options=request_options,
        )

    def list_calendar_events(
        self, *, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListCalendarEventsErrorBody]:
        """List content calendar events for the selected workspace, including timing, status, and content details. Use
        returned cursors to read additional pages. This only reads the calendar.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendar/events"),
            query_params=[param[str | None]("cursor", cursor)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_calendar_events_error_mapper,
            request_options=request_options,
        )

    def update_calendar_event(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateCalendarEventErrorBody]:
        """Update an existing calendar event by id. Supply changed fields in body, such as scheduled_at, timezone,
        event_title, or scheduled_content_text. Overwrites stored event fields and can change when the content
        publishes; returns the updated event. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
            http_method="PATCH",
            url_template=self._server.default("/calendar/events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=update_calendar_event_error_mapper,
            request_options=request_options,
        )


class AsyncCalendarWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_bulk_fill_job(
        self,
        idempotency_key: str,
        body: CalendarBulkFillRequest | CalendarBulkFillRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, CreateBulkFillJobErrorBody]:
        """Create an asynchronous job to schedule 1-200 supplied social posts in the selected workspace. Each post
        specifies its platform, caption, and scheduledAt time with an offset, plus its destination and optional media.
        This creates publishable scheduled content subject to workspace approval rules. Returns a job id;
        aidelly_get_bulk_fill_job reports progress and completion. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
            url_template=self._server.default("/calendar/bulk-fill"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[CalendarBulkFillRequest | CalendarBulkFillRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=create_bulk_fill_job_error_mapper,
            request_options=request_options,
        )

    async def delete_calendar_event(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DeleteCalendarEventErrorBody]:
        """Delete a calendar event by id from the selected workspace. Removes the stored event, or cancels the post when
        the calendar uses scheduled posts as its backing store. Returns the deletion result. Retry-safe: a repeat call
        with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/calendar/events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=delete_calendar_event_error_mapper,
            request_options=request_options,
        )

    async def delete_calendar_share_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarShareLinksResponse, DeleteCalendarShareLinkErrorBody]:
        """Permanently deletes a calendar share link. The public ``/calendar/share/`` URL stops resolving immediately.

        The in-app surface only disables a link (``is_enabled = false``); this is the hard delete. Unknown ids and ids
        belonging to another workspace both return 404 — there is no distinct code for "exists but not yours".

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
            url_template=self._server.default("/calendar/share-links/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[CalendarShareLinksResponse],
            error_mapper=delete_calendar_share_link_error_mapper,
            request_options=request_options,
        )

    async def get_bulk_fill_job(
        self, job_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, GetBulkFillJobErrorBody]:
        """Read the status of a previously created bulk calendar fill job by jobId. Returns job progress or completion
        status; a successful job creation response alone does not mean all posts were scheduled. Does not create or
        retry posts.

        Args:
            job_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendar/bulk-fill/{jobId}"),
            path_params=[param[UUID]("jobId", job_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=get_bulk_fill_job_error_mapper,
            request_options=request_options,
        )

    async def list_calendar_events(
        self, *, cursor: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListCalendarEventsErrorBody]:
        """List content calendar events for the selected workspace, including timing, status, and content details. Use
        returned cursors to read additional pages. This only reads the calendar.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendar/events"),
            query_params=[param[str | None]("cursor", cursor)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_calendar_events_error_mapper,
            request_options=request_options,
        )

    async def update_calendar_event(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateCalendarEventErrorBody]:
        """Update an existing calendar event by id. Supply changed fields in body, such as scheduled_at, timezone,
        event_title, or scheduled_content_text. Overwrites stored event fields and can change when the content
        publishes; returns the updated event. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
            http_method="PATCH",
            url_template=self._server.default("/calendar/events/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=update_calendar_event_error_mapper,
            request_options=request_options,
        )
