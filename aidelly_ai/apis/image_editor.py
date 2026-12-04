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
from ..errors.list_image_editor_outputs_error import (
    ListImageEditorOutputsErrorBody,
    list_image_editor_outputs_error_mapper,
)
from ..models.generic_list_response import GenericListResponse
from ..server.server import Server


class ImageEditor:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImageEditorWithRawResponse(client, server, auth)

    def list_image_editor_outputs(
        self,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenericListResponse:
        """Returns the workspace's saved AI-generated and edited image outputs, freshest first.

        Args:
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic list envelope. Used by list endpoints whose item shape is described in the endpoint summary rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_image_editor_outputs(
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ImageEditorWithRawResponse:
        return self._with_raw_response


class AsyncImageEditor:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImageEditorWithRawResponse(client, server, auth)

    async def list_image_editor_outputs(
        self,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenericListResponse:
        """Returns the workspace's saved AI-generated and edited image outputs, freshest first.

        Args:
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic list envelope. Used by list endpoints whose item shape is described in the endpoint summary rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_image_editor_outputs(
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncImageEditorWithRawResponse:
        return self._with_raw_response


class ImageEditorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_editor_outputs(
        self,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericListResponse, ListImageEditorOutputsErrorBody]:
        """Returns the workspace's saved AI-generated and edited image outputs, freshest first.

        Args:
            limit: Value sent with the request.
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
            url_template=self._server.default("/image-editor/outputs"),
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericListResponse],
            error_mapper=list_image_editor_outputs_error_mapper,
            request_options=request_options,
        )


class AsyncImageEditorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_image_editor_outputs(
        self,
        *,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericListResponse, ListImageEditorOutputsErrorBody]:
        """Returns the workspace's saved AI-generated and edited image outputs, freshest first.

        Args:
            limit: Value sent with the request.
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
            url_template=self._server.default("/image-editor/outputs"),
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericListResponse],
            error_mapper=list_image_editor_outputs_error_mapper,
            request_options=request_options,
        )
