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
from ..errors.create_report_error import CreateReportErrorBody, create_report_error_mapper
from ..errors.create_report_schedule_error import CreateReportScheduleErrorBody, create_report_schedule_error_mapper
from ..errors.delete_report_schedule_error import DeleteReportScheduleErrorBody, delete_report_schedule_error_mapper
from ..errors.get_report_error import GetReportErrorBody, get_report_error_mapper
from ..errors.get_report_schedule_error import GetReportScheduleErrorBody, get_report_schedule_error_mapper
from ..errors.list_report_schedules_error import ListReportSchedulesErrorBody, list_report_schedules_error_mapper
from ..errors.list_reports_error import ListReportsErrorBody, list_reports_error_mapper
from ..errors.update_report_schedule_error import UpdateReportScheduleErrorBody, update_report_schedule_error_mapper
from ..models.reports_request import ReportsRequest, ReportsRequestDict
from ..models.reports_response import ReportsResponse
from ..models.reports_response_with_data_as_data_reports_response import ReportsResponseWithDataAsDataReportsResponse
from ..models.reports_schedules_request import ReportsSchedulesRequest, ReportsSchedulesRequestDict
from ..models.reports_schedules_request_update_report_schedule import (
    ReportsSchedulesRequestUpdateReportSchedule,
    ReportsSchedulesRequestUpdateReportScheduleDict,
)
from ..models.reports_schedules_response import ReportsSchedulesResponse
from ..models.reports_schedules_response_create_report_schedule import ReportsSchedulesResponseCreateReportSchedule
from ..models.reports_schedules_response_delete_report_schedule import ReportsSchedulesResponseDeleteReportSchedule
from ..models.reports_schedules_response_get_report_schedule import ReportsSchedulesResponseGetReportSchedule
from ..models.reports_schedules_response_update_report_schedule import ReportsSchedulesResponseUpdateReportSchedule
from ..server.server import Server


class Reports:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReportsWithRawResponse(client, server, auth)

    def create_report(
        self,
        idempotency_key: str,
        body: ReportsRequest | ReportsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsResponseWithDataAsDataReportsResponse:
        """Create a report for a date range and synchronously build its analytics snapshot from the workspace's
        connected accounts. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            Report created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_report(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def create_report_schedule(
        self,
        idempotency_key: str,
        body: ReportsSchedulesRequest | ReportsSchedulesRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseCreateReportSchedule:
        """Create a new report schedule. Soft-capped at 10 active schedules per workspace.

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
            Schedule created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_report_schedule(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def delete_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseDeleteReportSchedule:
        """Soft-delete a report schedule (sets active=false, idempotent).

        Args:
            id_: Schedule ID
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schedule deleted (soft-delete via active=false)

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.delete_report_schedule(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def get_report(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsResponseWithDataAsDataReportsResponse:
        """Retrieve a single report by ID (workspace-scoped).

        Args:
            id_: Report ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Report fetched

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_report(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def get_report_schedule(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseGetReportSchedule:
        """Retrieve a single report schedule by ID (workspace-scoped).

        Args:
            id_: Schedule ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schedule fetched

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_report_schedule(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_report_schedules(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        active: bool | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponse:
        """List all report schedules in the workspace with pagination and active status filtering.

        Args:
            limit: Number of schedules to return (1-200, default 50)
            offset: Number of schedules to skip (default 0)
            active: Filter by active status (true|false)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schedules listed

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_report_schedules(
                limit=limit,
                offset=offset,
                active=active,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def list_reports(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsResponse:
        """List all reports in the workspace with pagination.

        Args:
            limit: Number of reports to return (1-200, default 50)
            offset: Number of reports to skip (default 0)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Reports listed

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_reports(
                limit=limit,
                offset=offset,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def update_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ReportsSchedulesRequestUpdateReportSchedule | ReportsSchedulesRequestUpdateReportScheduleDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseUpdateReportSchedule:
        """Update a report schedule (idempotent).

        Args:
            id_: Schedule ID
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
            Schedule updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.update_report_schedule(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ReportsWithRawResponse:
        return self._with_raw_response


class AsyncReports:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReportsWithRawResponse(client, server, auth)

    async def create_report(
        self,
        idempotency_key: str,
        body: ReportsRequest | ReportsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsResponseWithDataAsDataReportsResponse:
        """Create a report for a date range and synchronously build its analytics snapshot from the workspace's
        connected accounts. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            Report created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_report(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def create_report_schedule(
        self,
        idempotency_key: str,
        body: ReportsSchedulesRequest | ReportsSchedulesRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseCreateReportSchedule:
        """Create a new report schedule. Soft-capped at 10 active schedules per workspace.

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
            Schedule created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_report_schedule(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def delete_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseDeleteReportSchedule:
        """Soft-delete a report schedule (sets active=false, idempotent).

        Args:
            id_: Schedule ID
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schedule deleted (soft-delete via active=false)

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_report_schedule(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def get_report(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsResponseWithDataAsDataReportsResponse:
        """Retrieve a single report by ID (workspace-scoped).

        Args:
            id_: Report ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Report fetched

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_report(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def get_report_schedule(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseGetReportSchedule:
        """Retrieve a single report schedule by ID (workspace-scoped).

        Args:
            id_: Schedule ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schedule fetched

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_report_schedule(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_report_schedules(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        active: bool | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponse:
        """List all report schedules in the workspace with pagination and active status filtering.

        Args:
            limit: Number of schedules to return (1-200, default 50)
            offset: Number of schedules to skip (default 0)
            active: Filter by active status (true|false)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schedules listed

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_report_schedules(
                limit=limit,
                offset=offset,
                active=active,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def list_reports(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsResponse:
        """List all reports in the workspace with pagination.

        Args:
            limit: Number of reports to return (1-200, default 50)
            offset: Number of reports to skip (default 0)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Reports listed

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_reports(
                limit=limit,
                offset=offset,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def update_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ReportsSchedulesRequestUpdateReportSchedule | ReportsSchedulesRequestUpdateReportScheduleDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportsSchedulesResponseUpdateReportSchedule:
        """Update a report schedule (idempotent).

        Args:
            id_: Schedule ID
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
            Schedule updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.update_report_schedule(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReportsWithRawResponse:
        return self._with_raw_response


class ReportsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_report(
        self,
        idempotency_key: str,
        body: ReportsRequest | ReportsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsResponseWithDataAsDataReportsResponse, CreateReportErrorBody]:
        """Create a report for a date range and synchronously build its analytics snapshot from the workspace's
        connected accounts. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/reports"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ReportsRequest | ReportsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsResponseWithDataAsDataReportsResponse],
            error_mapper=create_report_error_mapper,
            request_options=request_options,
        )

    def create_report_schedule(
        self,
        idempotency_key: str,
        body: ReportsSchedulesRequest | ReportsSchedulesRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseCreateReportSchedule, CreateReportScheduleErrorBody]:
        """Create a new report schedule. Soft-capped at 10 active schedules per workspace.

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
            url_template=self._server.default("/reports/schedules"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ReportsSchedulesRequest | ReportsSchedulesRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsSchedulesResponseCreateReportSchedule],
            error_mapper=create_report_schedule_error_mapper,
            request_options=request_options,
        )

    def delete_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseDeleteReportSchedule, DeleteReportScheduleErrorBody]:
        """Soft-delete a report schedule (sets active=false, idempotent).

        Args:
            id_: Schedule ID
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
            url_template=self._server.default("/reports/schedules/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsSchedulesResponseDeleteReportSchedule],
            error_mapper=delete_report_schedule_error_mapper,
            request_options=request_options,
        )

    def get_report(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsResponseWithDataAsDataReportsResponse, GetReportErrorBody]:
        """Retrieve a single report by ID (workspace-scoped).

        Args:
            id_: Report ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsResponseWithDataAsDataReportsResponse],
            error_mapper=get_report_error_mapper,
            request_options=request_options,
        )

    def get_report_schedule(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseGetReportSchedule, GetReportScheduleErrorBody]:
        """Retrieve a single report schedule by ID (workspace-scoped).

        Args:
            id_: Schedule ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports/schedules/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsSchedulesResponseGetReportSchedule],
            error_mapper=get_report_schedule_error_mapper,
            request_options=request_options,
        )

    def list_report_schedules(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        active: bool | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponse, ListReportSchedulesErrorBody]:
        """List all report schedules in the workspace with pagination and active status filtering.

        Args:
            limit: Number of schedules to return (1-200, default 50)
            offset: Number of schedules to skip (default 0)
            active: Filter by active status (true|false)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports/schedules"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("active", active),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsSchedulesResponse],
            error_mapper=list_report_schedules_error_mapper,
            request_options=request_options,
        )

    def list_reports(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsResponse, ListReportsErrorBody]:
        """List all reports in the workspace with pagination.

        Args:
            limit: Number of reports to return (1-200, default 50)
            offset: Number of reports to skip (default 0)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsResponse],
            error_mapper=list_reports_error_mapper,
            request_options=request_options,
        )

    def update_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ReportsSchedulesRequestUpdateReportSchedule | ReportsSchedulesRequestUpdateReportScheduleDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseUpdateReportSchedule, UpdateReportScheduleErrorBody]:
        """Update a report schedule (idempotent).

        Args:
            id_: Schedule ID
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
            http_method="PUT",
            url_template=self._server.default("/reports/schedules/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[
                ReportsSchedulesRequestUpdateReportSchedule | ReportsSchedulesRequestUpdateReportScheduleDict
            ](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ReportsSchedulesResponseUpdateReportSchedule],
            error_mapper=update_report_schedule_error_mapper,
            request_options=request_options,
        )


class AsyncReportsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_report(
        self,
        idempotency_key: str,
        body: ReportsRequest | ReportsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsResponseWithDataAsDataReportsResponse, CreateReportErrorBody]:
        """Create a report for a date range and synchronously build its analytics snapshot from the workspace's
        connected accounts. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/reports"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ReportsRequest | ReportsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsResponseWithDataAsDataReportsResponse],
            error_mapper=create_report_error_mapper,
            request_options=request_options,
        )

    async def create_report_schedule(
        self,
        idempotency_key: str,
        body: ReportsSchedulesRequest | ReportsSchedulesRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseCreateReportSchedule, CreateReportScheduleErrorBody]:
        """Create a new report schedule. Soft-capped at 10 active schedules per workspace.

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
            url_template=self._server.default("/reports/schedules"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ReportsSchedulesRequest | ReportsSchedulesRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsSchedulesResponseCreateReportSchedule],
            error_mapper=create_report_schedule_error_mapper,
            request_options=request_options,
        )

    async def delete_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseDeleteReportSchedule, DeleteReportScheduleErrorBody]:
        """Soft-delete a report schedule (sets active=false, idempotent).

        Args:
            id_: Schedule ID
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
            url_template=self._server.default("/reports/schedules/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsSchedulesResponseDeleteReportSchedule],
            error_mapper=delete_report_schedule_error_mapper,
            request_options=request_options,
        )

    async def get_report(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsResponseWithDataAsDataReportsResponse, GetReportErrorBody]:
        """Retrieve a single report by ID (workspace-scoped).

        Args:
            id_: Report ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsResponseWithDataAsDataReportsResponse],
            error_mapper=get_report_error_mapper,
            request_options=request_options,
        )

    async def get_report_schedule(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseGetReportSchedule, GetReportScheduleErrorBody]:
        """Retrieve a single report schedule by ID (workspace-scoped).

        Args:
            id_: Schedule ID
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports/schedules/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsSchedulesResponseGetReportSchedule],
            error_mapper=get_report_schedule_error_mapper,
            request_options=request_options,
        )

    async def list_report_schedules(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        active: bool | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponse, ListReportSchedulesErrorBody]:
        """List all report schedules in the workspace with pagination and active status filtering.

        Args:
            limit: Number of schedules to return (1-200, default 50)
            offset: Number of schedules to skip (default 0)
            active: Filter by active status (true|false)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports/schedules"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("active", active),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsSchedulesResponse],
            error_mapper=list_report_schedules_error_mapper,
            request_options=request_options,
        )

    async def list_reports(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsResponse, ListReportsErrorBody]:
        """List all reports in the workspace with pagination.

        Args:
            limit: Number of reports to return (1-200, default 50)
            offset: Number of reports to skip (default 0)
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reports"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsResponse],
            error_mapper=list_reports_error_mapper,
            request_options=request_options,
        )

    async def update_report_schedule(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ReportsSchedulesRequestUpdateReportSchedule | ReportsSchedulesRequestUpdateReportScheduleDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportsSchedulesResponseUpdateReportSchedule, UpdateReportScheduleErrorBody]:
        """Update a report schedule (idempotent).

        Args:
            id_: Schedule ID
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
            http_method="PUT",
            url_template=self._server.default("/reports/schedules/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[
                ReportsSchedulesRequestUpdateReportSchedule | ReportsSchedulesRequestUpdateReportScheduleDict
            ](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ReportsSchedulesResponseUpdateReportSchedule],
            error_mapper=update_report_schedule_error_mapper,
            request_options=request_options,
        )
