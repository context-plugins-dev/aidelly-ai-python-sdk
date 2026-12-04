from __future__ import annotations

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
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_ai_credit_balance_error import GetAiCreditBalanceErrorBody, get_ai_credit_balance_error_mapper
from ..errors.get_usage_error import GetUsageErrorBody, get_usage_error_mapper
from ..models.ai_credit_balance_envelope import AiCreditBalanceEnvelope
from ..models.usage_envelope import UsageEnvelope
from ..server.server import Server


class Usage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsageWithRawResponse(client, server, auth)

    def get_ai_credit_balance(self, *, request_options: RequestOptionsOrDict | None = None) -> AiCreditBalanceEnvelope:
        """Returns the workspace's current AI credit balance and allocation details. Includes plan credits, trial
        credits, purchased credits, and usage metrics. No query parameters required; scoped to the authenticated user's
        workspace (via X-Aidelly-Workspace-Id header or workspace-scoped API key).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI credit balance snapshot

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.get_ai_credit_balance(request_options=request_options))

    def get_usage(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Get usage metrics and current plan-aware limits for the API key.

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Usage metrics

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.get_usage(from_=from_, to=to, request_options=request_options))

    @property
    def with_raw_response(self) -> UsageWithRawResponse:
        return self._with_raw_response


class AsyncUsage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsageWithRawResponse(client, server, auth)

    async def get_ai_credit_balance(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AiCreditBalanceEnvelope:
        """Returns the workspace's current AI credit balance and allocation details. Includes plan credits, trial
        credits, purchased credits, and usage metrics. No query parameters required; scoped to the authenticated user's
        workspace (via X-Aidelly-Workspace-Id header or workspace-scoped API key).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI credit balance snapshot

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.get_ai_credit_balance(request_options=request_options))

    async def get_usage(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Get usage metrics and current plan-aware limits for the API key.

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Usage metrics

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.get_usage(from_=from_, to=to, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUsageWithRawResponse:
        return self._with_raw_response


class UsageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_ai_credit_balance(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AiCreditBalanceEnvelope, GetAiCreditBalanceErrorBody]:
        """Returns the workspace's current AI credit balance and allocation details. Includes plan credits, trial
        credits, purchased credits, and usage metrics. No query parameters required; scoped to the authenticated user's
        workspace (via X-Aidelly-Workspace-Id header or workspace-scoped API key).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ai-credits"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[AiCreditBalanceEnvelope],
            error_mapper=get_ai_credit_balance_error_mapper,
            request_options=request_options,
        )

    def get_usage(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetUsageErrorBody]:
        """Get usage metrics and current plan-aware limits for the API key.

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usage"),
            query_params=[param[RFC3339DateTime | None]("from", from_), param[RFC3339DateTime | None]("to", to)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=get_usage_error_mapper,
            request_options=request_options,
        )


class AsyncUsageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_ai_credit_balance(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AiCreditBalanceEnvelope, GetAiCreditBalanceErrorBody]:
        """Returns the workspace's current AI credit balance and allocation details. Includes plan credits, trial
        credits, purchased credits, and usage metrics. No query parameters required; scoped to the authenticated user's
        workspace (via X-Aidelly-Workspace-Id header or workspace-scoped API key).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ai-credits"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[AiCreditBalanceEnvelope],
            error_mapper=get_ai_credit_balance_error_mapper,
            request_options=request_options,
        )

    async def get_usage(
        self,
        *,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetUsageErrorBody]:
        """Get usage metrics and current plan-aware limits for the API key.

        Args:
            from_: Value sent with the request.
            to: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usage"),
            query_params=[param[RFC3339DateTime | None]("from", from_), param[RFC3339DateTime | None]("to", to)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=get_usage_error_mapper,
            request_options=request_options,
        )
