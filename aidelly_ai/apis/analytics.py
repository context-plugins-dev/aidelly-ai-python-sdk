from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_analytics_summary_error import GetAnalyticsSummaryErrorBody, get_analytics_summary_error_mapper
from ..errors.get_analytics_unified_error import GetAnalyticsUnifiedErrorBody, get_analytics_unified_error_mapper
from ..errors.list_analytics_insights_error import ListAnalyticsInsightsErrorBody, list_analytics_insights_error_mapper
from ..errors.regenerate_analytics_insights_error import (
    RegenerateAnalyticsInsightsErrorBody,
    regenerate_analytics_insights_error_mapper,
)
from ..errors.update_analytics_insight_error import (
    UpdateAnalyticsInsightErrorBody,
    update_analytics_insight_error_mapper,
)
from ..models.analytics_insights_request import AnalyticsInsightsRequest, AnalyticsInsightsRequestDict
from ..models.analytics_insights_request_update_analytics_insight import (
    AnalyticsInsightsRequestUpdateAnalyticsInsight,
    AnalyticsInsightsRequestUpdateAnalyticsInsightDict,
)
from ..models.enums.dismissed import DismissedOrStr
from ..models.usage_envelope import UsageEnvelope
from ..server.server import Server


class Analytics:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnalyticsWithRawResponse(client, server, auth)

    def get_analytics_summary(
        self,
        *,
        timeframe: str | None = "7d",
        start_date: Date | None = None,
        end_date: Date | None = None,
        include_insights: bool | None = True,
        include_activity: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Get aggregated analytics summary for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Metrics are aggregated across all connected accounts in the
        workspace.

        Args:
            timeframe: Time window in days (e.g. 7d, 30d). Min: 1d, Max: 365d. Default: 7d
            start_date: ISO date string (YYYY-MM-DD). Overrides timeframe if provided.
            end_date: ISO date string (YYYY-MM-DD). End of range (inclusive).
            include_insights: Include AI-generated insights (if available).
            include_activity: Include recent activity logs (reserved for future use).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Invalid query or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_QUERY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.get_analytics_summary(
                timeframe=timeframe,
                start_date=start_date,
                end_date=end_date,
                include_insights=include_insights,
                include_activity=include_activity,
                request_options=request_options,
            ),
        )

    def get_analytics_unified(
        self,
        from_: Date,
        to: Date,
        *,
        platforms: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Fetch unified analytics rows (mart + live provider data) for a workspace. X data is never read live here; it
        comes from the last in-app refresh or nightly run. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Each row represents metrics for a post/account on a specific
        date. Date parameters must be ISO dates (YYYY-MM-DD); full ISO timestamps are rejected.

        Args:
            from_: Start date (YYYY-MM-DD, required). ISO timestamps will be rejected.
            to: End date (YYYY-MM-DD, required, inclusive). ISO timestamps will be rejected.
            platforms: Comma-separated list of platforms to include (e.g. x,instagram,tiktok). If omitted, all platforms
                are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Invalid query or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_QUERY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.get_analytics_unified(
                from_, to, platforms=platforms, request_options=request_options
            ),
        )

    def list_analytics_insights(
        self,
        *,
        platforms: str | None = None,
        limit: int | None = 10,
        type_: str | None = None,
        dismissed: DismissedOrStr | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """List AI-generated analytics insights for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Insights are only available after generation (via POST
        /analytics/insights or in-app).

        Args:
            platforms: Comma-separated list of platforms to filter by (e.g. x,instagram).
            limit: Maximum number of insights to return. Default: 10
            type_: Filter by insight type (e.g. performance, content, engagement).
            dismissed: Filter by dismissed status. If omitted, returns both.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Invalid query or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_QUERY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_analytics_insights(
                platforms=platforms,
                limit=limit,
                type_=type_,
                dismissed=dismissed,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def regenerate_analytics_insights(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequest | AnalyticsInsightsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Trigger AI-powered analytics insights generation for a workspace. Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            Insights envelope. With ``coach: true`` and enough data the response keeps ``insights[]`` (one entry per
            coach pattern, ``metadata.coachRunId`` and ``metadata.evidencePostIds``) and adds ``coach`` with ``runId``,
            ``summary``, ``patterns``, ``repeat``, ``change`` and ``testNext``; the run is saved with trigger ``api``.
            ``coach.runId`` is null when the run could not be saved; the call was still charged and the result is
            complete. When the coach could not run, ``coachUnavailable`` is ``disabled``, ``insufficient_data`` or
            ``generation_failed``, ``insights[]`` is the rule-based output, and nothing is charged.

        Raises:
            ApiError: Invalid request or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_BODY_INVALID, including a coach range over 90 days) API key missing, invalid, or expired API
                key scope or context restriction failed Rate limited, or (coach only) out of AI credits
                (PUBLIC_API_PLAN_LIMIT_EXCEEDED, limit key ai_credits.text), or (coach only) more than 5 coach runs a
                minute for the API key (PUBLIC_API_RATE_LIMITED, with Retry-After) Unexpected server-side failure Coach
                only. The AI credit charge could not be recorded, so the result was withheld
                (PUBLIC_API_AI_CREDIT_CHARGE_FAILED). Retry with the same idempotency key. ``error`` is ``ErrorEnvelope
                | RawError``."""
        return unwrap(
            self._with_raw_response.regenerate_analytics_insights(
                idempotency_key, body, request_options=request_options
            ),
        )

    def update_analytics_insight(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequestUpdateAnalyticsInsight | AnalyticsInsightsRequestUpdateAnalyticsInsightDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Perform an action on an analytics insight (view, dismiss, act_upon). Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            ApiError: Invalid request or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_BODY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed Resource not found API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.update_analytics_insight(idempotency_key, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AnalyticsWithRawResponse:
        return self._with_raw_response


class AsyncAnalytics:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnalyticsWithRawResponse(client, server, auth)

    async def get_analytics_summary(
        self,
        *,
        timeframe: str | None = "7d",
        start_date: Date | None = None,
        end_date: Date | None = None,
        include_insights: bool | None = True,
        include_activity: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Get aggregated analytics summary for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Metrics are aggregated across all connected accounts in the
        workspace.

        Args:
            timeframe: Time window in days (e.g. 7d, 30d). Min: 1d, Max: 365d. Default: 7d
            start_date: ISO date string (YYYY-MM-DD). Overrides timeframe if provided.
            end_date: ISO date string (YYYY-MM-DD). End of range (inclusive).
            include_insights: Include AI-generated insights (if available).
            include_activity: Include recent activity logs (reserved for future use).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Invalid query or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_QUERY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.get_analytics_summary(
                timeframe=timeframe,
                start_date=start_date,
                end_date=end_date,
                include_insights=include_insights,
                include_activity=include_activity,
                request_options=request_options,
            ),
        )

    async def get_analytics_unified(
        self,
        from_: Date,
        to: Date,
        *,
        platforms: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Fetch unified analytics rows (mart + live provider data) for a workspace. X data is never read live here; it
        comes from the last in-app refresh or nightly run. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Each row represents metrics for a post/account on a specific
        date. Date parameters must be ISO dates (YYYY-MM-DD); full ISO timestamps are rejected.

        Args:
            from_: Start date (YYYY-MM-DD, required). ISO timestamps will be rejected.
            to: End date (YYYY-MM-DD, required, inclusive). ISO timestamps will be rejected.
            platforms: Comma-separated list of platforms to include (e.g. x,instagram,tiktok). If omitted, all platforms
                are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Invalid query or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_QUERY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.get_analytics_unified(
                from_, to, platforms=platforms, request_options=request_options
            ),
        )

    async def list_analytics_insights(
        self,
        *,
        platforms: str | None = None,
        limit: int | None = 10,
        type_: str | None = None,
        dismissed: DismissedOrStr | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """List AI-generated analytics insights for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Insights are only available after generation (via POST
        /analytics/insights or in-app).

        Args:
            platforms: Comma-separated list of platforms to filter by (e.g. x,instagram).
            limit: Maximum number of insights to return. Default: 10
            type_: Filter by insight type (e.g. performance, content, engagement).
            dismissed: Filter by dismissed status. If omitted, returns both.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Invalid query or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_QUERY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_analytics_insights(
                platforms=platforms,
                limit=limit,
                type_=type_,
                dismissed=dismissed,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def regenerate_analytics_insights(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequest | AnalyticsInsightsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Trigger AI-powered analytics insights generation for a workspace. Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            Insights envelope. With ``coach: true`` and enough data the response keeps ``insights[]`` (one entry per
            coach pattern, ``metadata.coachRunId`` and ``metadata.evidencePostIds``) and adds ``coach`` with ``runId``,
            ``summary``, ``patterns``, ``repeat``, ``change`` and ``testNext``; the run is saved with trigger ``api``.
            ``coach.runId`` is null when the run could not be saved; the call was still charged and the result is
            complete. When the coach could not run, ``coachUnavailable`` is ``disabled``, ``insufficient_data`` or
            ``generation_failed``, ``insights[]`` is the rule-based output, and nothing is charged.

        Raises:
            ApiError: Invalid request or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_BODY_INVALID, including a coach range over 90 days) API key missing, invalid, or expired API
                key scope or context restriction failed Rate limited, or (coach only) out of AI credits
                (PUBLIC_API_PLAN_LIMIT_EXCEEDED, limit key ai_credits.text), or (coach only) more than 5 coach runs a
                minute for the API key (PUBLIC_API_RATE_LIMITED, with Retry-After) Unexpected server-side failure Coach
                only. The AI credit charge could not be recorded, so the result was withheld
                (PUBLIC_API_AI_CREDIT_CHARGE_FAILED). Retry with the same idempotency key. ``error`` is ``ErrorEnvelope
                | RawError``."""
        return unwrap(
            await self._with_raw_response.regenerate_analytics_insights(
                idempotency_key, body, request_options=request_options
            ),
        )

    async def update_analytics_insight(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequestUpdateAnalyticsInsight | AnalyticsInsightsRequestUpdateAnalyticsInsightDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Perform an action on an analytics insight (view, dismiss, act_upon). Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            ApiError: Invalid request or missing workspace context (PUBLIC_API_WORKSPACE_REQUIRED or
                PUBLIC_API_BODY_INVALID) API key missing, invalid, or expired API key scope or context restriction
                failed Resource not found API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.update_analytics_insight(
                idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAnalyticsWithRawResponse:
        return self._with_raw_response


class AnalyticsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_analytics_summary(
        self,
        *,
        timeframe: str | None = "7d",
        start_date: Date | None = None,
        end_date: Date | None = None,
        include_insights: bool | None = True,
        include_activity: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetAnalyticsSummaryErrorBody]:
        """Get aggregated analytics summary for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Metrics are aggregated across all connected accounts in the
        workspace.

        Args:
            timeframe: Time window in days (e.g. 7d, 30d). Min: 1d, Max: 365d. Default: 7d
            start_date: ISO date string (YYYY-MM-DD). Overrides timeframe if provided.
            end_date: ISO date string (YYYY-MM-DD). End of range (inclusive).
            include_insights: Include AI-generated insights (if available).
            include_activity: Include recent activity logs (reserved for future use).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics/summary"),
            query_params=[
                param[str | None]("timeframe", timeframe),
                param[Date | None]("startDate", start_date),
                param[Date | None]("endDate", end_date),
                param[bool | None]("includeInsights", include_insights),
                param[bool | None]("includeActivity", include_activity),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=get_analytics_summary_error_mapper,
            request_options=request_options,
        )

    def get_analytics_unified(
        self,
        from_: Date,
        to: Date,
        *,
        platforms: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetAnalyticsUnifiedErrorBody]:
        """Fetch unified analytics rows (mart + live provider data) for a workspace. X data is never read live here; it
        comes from the last in-app refresh or nightly run. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Each row represents metrics for a post/account on a specific
        date. Date parameters must be ISO dates (YYYY-MM-DD); full ISO timestamps are rejected.

        Args:
            from_: Start date (YYYY-MM-DD, required). ISO timestamps will be rejected.
            to: End date (YYYY-MM-DD, required, inclusive). ISO timestamps will be rejected.
            platforms: Comma-separated list of platforms to include (e.g. x,instagram,tiktok). If omitted, all platforms
                are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics/unified"),
            query_params=[param[Date]("from", from_), param[Date]("to", to), param[str | None]("platforms", platforms)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=get_analytics_unified_error_mapper,
            request_options=request_options,
        )

    def list_analytics_insights(
        self,
        *,
        platforms: str | None = None,
        limit: int | None = 10,
        type_: str | None = None,
        dismissed: DismissedOrStr | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListAnalyticsInsightsErrorBody]:
        """List AI-generated analytics insights for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Insights are only available after generation (via POST
        /analytics/insights or in-app).

        Args:
            platforms: Comma-separated list of platforms to filter by (e.g. x,instagram).
            limit: Maximum number of insights to return. Default: 10
            type_: Filter by insight type (e.g. performance, content, engagement).
            dismissed: Filter by dismissed status. If omitted, returns both.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics/insights"),
            query_params=[
                param[str | None]("platforms", platforms),
                param[int | None]("limit", limit),
                param[str | None]("type", type_),
                param[DismissedOrStr | None]("dismissed", dismissed),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_analytics_insights_error_mapper,
            request_options=request_options,
        )

    def regenerate_analytics_insights(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequest | AnalyticsInsightsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, RegenerateAnalyticsInsightsErrorBody]:
        """Trigger AI-powered analytics insights generation for a workspace. Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            url_template=self._server.default("/analytics/insights"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[AnalyticsInsightsRequest | AnalyticsInsightsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=regenerate_analytics_insights_error_mapper,
            request_options=request_options,
        )

    def update_analytics_insight(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequestUpdateAnalyticsInsight | AnalyticsInsightsRequestUpdateAnalyticsInsightDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateAnalyticsInsightErrorBody]:
        """Perform an action on an analytics insight (view, dismiss, act_upon). Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            http_method="PATCH",
            url_template=self._server.default("/analytics/insights"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[
                AnalyticsInsightsRequestUpdateAnalyticsInsight | AnalyticsInsightsRequestUpdateAnalyticsInsightDict
            ](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=update_analytics_insight_error_mapper,
            request_options=request_options,
        )


class AsyncAnalyticsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_analytics_summary(
        self,
        *,
        timeframe: str | None = "7d",
        start_date: Date | None = None,
        end_date: Date | None = None,
        include_insights: bool | None = True,
        include_activity: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetAnalyticsSummaryErrorBody]:
        """Get aggregated analytics summary for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Metrics are aggregated across all connected accounts in the
        workspace.

        Args:
            timeframe: Time window in days (e.g. 7d, 30d). Min: 1d, Max: 365d. Default: 7d
            start_date: ISO date string (YYYY-MM-DD). Overrides timeframe if provided.
            end_date: ISO date string (YYYY-MM-DD). End of range (inclusive).
            include_insights: Include AI-generated insights (if available).
            include_activity: Include recent activity logs (reserved for future use).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics/summary"),
            query_params=[
                param[str | None]("timeframe", timeframe),
                param[Date | None]("startDate", start_date),
                param[Date | None]("endDate", end_date),
                param[bool | None]("includeInsights", include_insights),
                param[bool | None]("includeActivity", include_activity),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=get_analytics_summary_error_mapper,
            request_options=request_options,
        )

    async def get_analytics_unified(
        self,
        from_: Date,
        to: Date,
        *,
        platforms: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetAnalyticsUnifiedErrorBody]:
        """Fetch unified analytics rows (mart + live provider data) for a workspace. X data is never read live here; it
        comes from the last in-app refresh or nightly run. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Each row represents metrics for a post/account on a specific
        date. Date parameters must be ISO dates (YYYY-MM-DD); full ISO timestamps are rejected.

        Args:
            from_: Start date (YYYY-MM-DD, required). ISO timestamps will be rejected.
            to: End date (YYYY-MM-DD, required, inclusive). ISO timestamps will be rejected.
            platforms: Comma-separated list of platforms to include (e.g. x,instagram,tiktok). If omitted, all platforms
                are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics/unified"),
            query_params=[param[Date]("from", from_), param[Date]("to", to), param[str | None]("platforms", platforms)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=get_analytics_unified_error_mapper,
            request_options=request_options,
        )

    async def list_analytics_insights(
        self,
        *,
        platforms: str | None = None,
        limit: int | None = 10,
        type_: str | None = None,
        dismissed: DismissedOrStr | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListAnalyticsInsightsErrorBody]:
        """List AI-generated analytics insights for a workspace. Workspace context is required (pass workspace_id via
        x-aidelly-workspace-id header or MCP workspace_id). Insights are only available after generation (via POST
        /analytics/insights or in-app).

        Args:
            platforms: Comma-separated list of platforms to filter by (e.g. x,instagram).
            limit: Maximum number of insights to return. Default: 10
            type_: Filter by insight type (e.g. performance, content, engagement).
            dismissed: Filter by dismissed status. If omitted, returns both.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics/insights"),
            query_params=[
                param[str | None]("platforms", platforms),
                param[int | None]("limit", limit),
                param[str | None]("type", type_),
                param[DismissedOrStr | None]("dismissed", dismissed),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_analytics_insights_error_mapper,
            request_options=request_options,
        )

    async def regenerate_analytics_insights(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequest | AnalyticsInsightsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, RegenerateAnalyticsInsightsErrorBody]:
        """Trigger AI-powered analytics insights generation for a workspace. Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            url_template=self._server.default("/analytics/insights"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[AnalyticsInsightsRequest | AnalyticsInsightsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=regenerate_analytics_insights_error_mapper,
            request_options=request_options,
        )

    async def update_analytics_insight(
        self,
        idempotency_key: str,
        body: AnalyticsInsightsRequestUpdateAnalyticsInsight | AnalyticsInsightsRequestUpdateAnalyticsInsightDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateAnalyticsInsightErrorBody]:
        """Perform an action on an analytics insight (view, dismiss, act_upon). Workspace context is required (pass
        workspace_id via x-aidelly-workspace-id header or MCP workspace_id).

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
            http_method="PATCH",
            url_template=self._server.default("/analytics/insights"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[
                AnalyticsInsightsRequestUpdateAnalyticsInsight | AnalyticsInsightsRequestUpdateAnalyticsInsightDict
            ](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=update_analytics_insight_error_mapper,
            request_options=request_options,
        )
