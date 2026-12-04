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
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_social_connections_error import ListSocialConnectionsErrorBody, list_social_connections_error_mapper
from ..models.social_connections_envelope import SocialConnectionsEnvelope
from ..server.server import Server


class Connections:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectionsWithRawResponse(client, server, auth)

    def list_social_connections(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SocialConnectionsEnvelope:
        """List available social connections for publishing.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Social connections

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_social_connections(
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ConnectionsWithRawResponse:
        return self._with_raw_response


class AsyncConnections:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectionsWithRawResponse(client, server, auth)

    async def list_social_connections(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SocialConnectionsEnvelope:
        """List available social connections for publishing.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Social connections

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_social_connections(
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConnectionsWithRawResponse:
        return self._with_raw_response


class ConnectionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_social_connections(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SocialConnectionsEnvelope, ListSocialConnectionsErrorBody]:
        """List available social connections for publishing.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/social-connections"),
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[SocialConnectionsEnvelope],
            error_mapper=list_social_connections_error_mapper,
            request_options=request_options,
        )


class AsyncConnectionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_social_connections(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SocialConnectionsEnvelope, ListSocialConnectionsErrorBody]:
        """List available social connections for publishing.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/social-connections"),
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[SocialConnectionsEnvelope],
            error_mapper=list_social_connections_error_mapper,
            request_options=request_options,
        )
