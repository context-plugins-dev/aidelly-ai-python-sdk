from __future__ import annotations

from uuid import UUID

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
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
from ..errors.create_destination_preset_error import (
    CreateDestinationPresetErrorBody,
    create_destination_preset_error_mapper,
)
from ..errors.list_destination_presets_error import (
    ListDestinationPresetsErrorBody,
    list_destination_presets_error_mapper,
)
from ..errors.preview_destination_preset_error import (
    PreviewDestinationPresetErrorBody,
    preview_destination_preset_error_mapper,
)
from ..models.destination_presets_preview_request import (
    DestinationPresetsPreviewRequest,
    DestinationPresetsPreviewRequestDict,
)
from ..models.destination_presets_preview_response import DestinationPresetsPreviewResponse
from ..models.destination_presets_request import DestinationPresetsRequest, DestinationPresetsRequestDict
from ..models.destination_presets_response import DestinationPresetsResponse
from ..models.destination_presets_response_create_destination_preset import (
    DestinationPresetsResponseCreateDestinationPreset,
)
from ..server.server import Server


class DestinationPresets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DestinationPresetsWithRawResponse(client, server, auth)

    def create_destination_preset(
        self,
        idempotency_key: str,
        body: DestinationPresetsRequest | DestinationPresetsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DestinationPresetsResponseCreateDestinationPreset:
        """Creates a preset that applies per-channel transformations (caption templates, hashtag swaps, UTM parameters,
        media offsets) when a post is published to multiple accounts. Plan-gated by the workspace's subscription tier.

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
            Destination preset created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict Content validation or publishing failed API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_destination_preset(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_destination_presets(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DestinationPresetsResponse:
        """Lists destination presets configured in the workspace. Presets define fan-out rules for publishing a single
        post to multiple accounts and platforms with per-channel transformations.

        Args:
            limit: Maximum number of presets to return
            offset: Number of presets to skip
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Destination presets list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_destination_presets(
                limit=limit,
                offset=offset,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def preview_destination_preset(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DestinationPresetsPreviewRequest | DestinationPresetsPreviewRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DestinationPresetsPreviewResponse:
        """Previews how a preset will transform a source post across its configured channels. Returns the derived
        per-channel posts without publishing them.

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
            Preview of transformed posts

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.preview_destination_preset(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> DestinationPresetsWithRawResponse:
        return self._with_raw_response


class AsyncDestinationPresets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDestinationPresetsWithRawResponse(client, server, auth)

    async def create_destination_preset(
        self,
        idempotency_key: str,
        body: DestinationPresetsRequest | DestinationPresetsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DestinationPresetsResponseCreateDestinationPreset:
        """Creates a preset that applies per-channel transformations (caption templates, hashtag swaps, UTM parameters,
        media offsets) when a post is published to multiple accounts. Plan-gated by the workspace's subscription tier.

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
            Destination preset created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict Content validation or publishing failed API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_destination_preset(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_destination_presets(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DestinationPresetsResponse:
        """Lists destination presets configured in the workspace. Presets define fan-out rules for publishing a single
        post to multiple accounts and platforms with per-channel transformations.

        Args:
            limit: Maximum number of presets to return
            offset: Number of presets to skip
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Destination presets list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_destination_presets(
                limit=limit,
                offset=offset,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def preview_destination_preset(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DestinationPresetsPreviewRequest | DestinationPresetsPreviewRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DestinationPresetsPreviewResponse:
        """Previews how a preset will transform a source post across its configured channels. Returns the derived
        per-channel posts without publishing them.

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
            Preview of transformed posts

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.preview_destination_preset(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDestinationPresetsWithRawResponse:
        return self._with_raw_response


class DestinationPresetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_destination_preset(
        self,
        idempotency_key: str,
        body: DestinationPresetsRequest | DestinationPresetsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DestinationPresetsResponseCreateDestinationPreset, CreateDestinationPresetErrorBody]:
        """Creates a preset that applies per-channel transformations (caption templates, hashtag swaps, UTM parameters,
        media offsets) when a post is published to multiple accounts. Plan-gated by the workspace's subscription tier.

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
            url_template=self._server.default("/destination-presets"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DestinationPresetsRequest | DestinationPresetsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[DestinationPresetsResponseCreateDestinationPreset],
            error_mapper=create_destination_preset_error_mapper,
            request_options=request_options,
        )

    def list_destination_presets(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DestinationPresetsResponse, ListDestinationPresetsErrorBody]:
        """Lists destination presets configured in the workspace. Presets define fan-out rules for publishing a single
        post to multiple accounts and platforms with per-channel transformations.

        Args:
            limit: Maximum number of presets to return
            offset: Number of presets to skip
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
            url_template=self._server.default("/destination-presets"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[DestinationPresetsResponse],
            error_mapper=list_destination_presets_error_mapper,
            request_options=request_options,
        )

    def preview_destination_preset(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DestinationPresetsPreviewRequest | DestinationPresetsPreviewRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DestinationPresetsPreviewResponse, PreviewDestinationPresetErrorBody]:
        """Previews how a preset will transform a source post across its configured channels. Returns the derived
        per-channel posts without publishing them.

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
            url_template=self._server.default("/destination-presets/{id}/preview"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DestinationPresetsPreviewRequest | DestinationPresetsPreviewRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[DestinationPresetsPreviewResponse],
            error_mapper=preview_destination_preset_error_mapper,
            request_options=request_options,
        )


class AsyncDestinationPresetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_destination_preset(
        self,
        idempotency_key: str,
        body: DestinationPresetsRequest | DestinationPresetsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DestinationPresetsResponseCreateDestinationPreset, CreateDestinationPresetErrorBody]:
        """Creates a preset that applies per-channel transformations (caption templates, hashtag swaps, UTM parameters,
        media offsets) when a post is published to multiple accounts. Plan-gated by the workspace's subscription tier.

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
            url_template=self._server.default("/destination-presets"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DestinationPresetsRequest | DestinationPresetsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[DestinationPresetsResponseCreateDestinationPreset],
            error_mapper=create_destination_preset_error_mapper,
            request_options=request_options,
        )

    async def list_destination_presets(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DestinationPresetsResponse, ListDestinationPresetsErrorBody]:
        """Lists destination presets configured in the workspace. Presets define fan-out rules for publishing a single
        post to multiple accounts and platforms with per-channel transformations.

        Args:
            limit: Maximum number of presets to return
            offset: Number of presets to skip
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
            url_template=self._server.default("/destination-presets"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[DestinationPresetsResponse],
            error_mapper=list_destination_presets_error_mapper,
            request_options=request_options,
        )

    async def preview_destination_preset(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DestinationPresetsPreviewRequest | DestinationPresetsPreviewRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DestinationPresetsPreviewResponse, PreviewDestinationPresetErrorBody]:
        """Previews how a preset will transform a source post across its configured channels. Returns the derived
        per-channel posts without publishing them.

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
            url_template=self._server.default("/destination-presets/{id}/preview"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DestinationPresetsPreviewRequest | DestinationPresetsPreviewRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[DestinationPresetsPreviewResponse],
            error_mapper=preview_destination_preset_error_mapper,
            request_options=request_options,
        )
