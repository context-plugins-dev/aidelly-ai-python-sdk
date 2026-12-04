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
from ..errors.get_bio_page_error import GetBioPageErrorBody, get_bio_page_error_mapper
from ..models.generic_response import GenericResponse
from ..server.server import Server


class Bio:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BioWithRawResponse(client, server, auth)

    def get_bio_page(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GenericResponse:
        """Returns the bio page configuration, ordered blocks, public URL, and email-signup count. Creates an empty page
        on first access.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic success envelope. Used by endpoints whose response shape is defined by the route description rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.get_bio_page(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BioWithRawResponse:
        return self._with_raw_response


class AsyncBio:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBioWithRawResponse(client, server, auth)

    async def get_bio_page(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GenericResponse:
        """Returns the bio page configuration, ordered blocks, public URL, and email-signup count. Creates an empty page
        on first access.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic success envelope. Used by endpoints whose response shape is defined by the route description rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.get_bio_page(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBioWithRawResponse:
        return self._with_raw_response


class BioWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_bio_page(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GenericResponse, GetBioPageErrorBody]:
        """Returns the bio page configuration, ordered blocks, public URL, and email-signup count. Creates an empty page
        on first access.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/bio"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericResponse],
            error_mapper=get_bio_page_error_mapper,
            request_options=request_options,
        )


class AsyncBioWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_bio_page(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GenericResponse, GetBioPageErrorBody]:
        """Returns the bio page configuration, ordered blocks, public URL, and email-signup count. Creates an empty page
        on first access.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/bio"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericResponse],
            error_mapper=get_bio_page_error_mapper,
            request_options=request_options,
        )
