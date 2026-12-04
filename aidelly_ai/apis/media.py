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
from ..errors.create_media_upload_url_error import CreateMediaUploadUrlErrorBody, create_media_upload_url_error_mapper
from ..errors.upload_media_error import UploadMediaErrorBody, upload_media_error_mapper
from ..models.media_direct_upload_envelope import MediaDirectUploadEnvelope
from ..models.media_direct_upload_request import MediaDirectUploadRequest, MediaDirectUploadRequestDict
from ..models.media_upload_envelope import MediaUploadEnvelope
from ..models.media_upload_url_request import MediaUploadUrlRequest, MediaUploadUrlRequestDict
from ..server.server import Server


class Media:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MediaWithRawResponse(client, server, auth)

    def create_media_upload_url(
        self,
        idempotency_key: str,
        body: MediaUploadUrlRequest | MediaUploadUrlRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MediaUploadEnvelope:
        """Create a media record and a signed Supabase Storage URL that the client uploads raw bytes to with an HTTP
        PUT. Works only for clients with direct network access to Supabase storage, such as Claude Code or a local CLI.
        Browser-sandboxed chat clients (ChatGPT, Claude.ai) block that network egress, so the hosted server hides this
        tool from them; aidelly_upload_media uploads server-side instead. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
            Signed upload URL created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_media_upload_url(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def upload_media(
        self,
        idempotency_key: str,
        body: MediaDirectUploadRequest | MediaDirectUploadRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MediaDirectUploadEnvelope:
        """Stores media server-side for MCP clients that cannot PUT bytes to a signed upload URL (for example ChatGPT
        Apps). Provide exactly one of ``file_base64``, ``data_url``, or ``source_url``. Returns ``media_id`` and
        ``read_url`` for post creation.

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
            Media uploaded and ready for post creation

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.upload_media(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MediaWithRawResponse:
        return self._with_raw_response


class AsyncMedia:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMediaWithRawResponse(client, server, auth)

    async def create_media_upload_url(
        self,
        idempotency_key: str,
        body: MediaUploadUrlRequest | MediaUploadUrlRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MediaUploadEnvelope:
        """Create a media record and a signed Supabase Storage URL that the client uploads raw bytes to with an HTTP
        PUT. Works only for clients with direct network access to Supabase storage, such as Claude Code or a local CLI.
        Browser-sandboxed chat clients (ChatGPT, Claude.ai) block that network egress, so the hosted server hides this
        tool from them; aidelly_upload_media uploads server-side instead. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
            Signed upload URL created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_media_upload_url(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def upload_media(
        self,
        idempotency_key: str,
        body: MediaDirectUploadRequest | MediaDirectUploadRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MediaDirectUploadEnvelope:
        """Stores media server-side for MCP clients that cannot PUT bytes to a signed upload URL (for example ChatGPT
        Apps). Provide exactly one of ``file_base64``, ``data_url``, or ``source_url``. Returns ``media_id`` and
        ``read_url`` for post creation.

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
            Media uploaded and ready for post creation

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.upload_media(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMediaWithRawResponse:
        return self._with_raw_response


class MediaWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_media_upload_url(
        self,
        idempotency_key: str,
        body: MediaUploadUrlRequest | MediaUploadUrlRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MediaUploadEnvelope, CreateMediaUploadUrlErrorBody]:
        """Create a media record and a signed Supabase Storage URL that the client uploads raw bytes to with an HTTP
        PUT. Works only for clients with direct network access to Supabase storage, such as Claude Code or a local CLI.
        Browser-sandboxed chat clients (ChatGPT, Claude.ai) block that network egress, so the hosted server hides this
        tool from them; aidelly_upload_media uploads server-side instead. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
            url_template=self._server.default("/media/upload-url"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[MediaUploadUrlRequest | MediaUploadUrlRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[MediaUploadEnvelope],
            error_mapper=create_media_upload_url_error_mapper,
            request_options=request_options,
        )

    def upload_media(
        self,
        idempotency_key: str,
        body: MediaDirectUploadRequest | MediaDirectUploadRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MediaDirectUploadEnvelope, UploadMediaErrorBody]:
        """Stores media server-side for MCP clients that cannot PUT bytes to a signed upload URL (for example ChatGPT
        Apps). Provide exactly one of ``file_base64``, ``data_url``, or ``source_url``. Returns ``media_id`` and
        ``read_url`` for post creation.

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
            url_template=self._server.default("/media/upload"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[MediaDirectUploadRequest | MediaDirectUploadRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[MediaDirectUploadEnvelope],
            error_mapper=upload_media_error_mapper,
            request_options=request_options,
        )


class AsyncMediaWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_media_upload_url(
        self,
        idempotency_key: str,
        body: MediaUploadUrlRequest | MediaUploadUrlRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MediaUploadEnvelope, CreateMediaUploadUrlErrorBody]:
        """Create a media record and a signed Supabase Storage URL that the client uploads raw bytes to with an HTTP
        PUT. Works only for clients with direct network access to Supabase storage, such as Claude Code or a local CLI.
        Browser-sandboxed chat clients (ChatGPT, Claude.ai) block that network egress, so the hosted server hides this
        tool from them; aidelly_upload_media uploads server-side instead. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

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
            url_template=self._server.default("/media/upload-url"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[MediaUploadUrlRequest | MediaUploadUrlRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[MediaUploadEnvelope],
            error_mapper=create_media_upload_url_error_mapper,
            request_options=request_options,
        )

    async def upload_media(
        self,
        idempotency_key: str,
        body: MediaDirectUploadRequest | MediaDirectUploadRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MediaDirectUploadEnvelope, UploadMediaErrorBody]:
        """Stores media server-side for MCP clients that cannot PUT bytes to a signed upload URL (for example ChatGPT
        Apps). Provide exactly one of ``file_base64``, ``data_url``, or ``source_url``. Returns ``media_id`` and
        ``read_url`` for post creation.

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
            url_template=self._server.default("/media/upload"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[MediaDirectUploadRequest | MediaDirectUploadRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[MediaDirectUploadEnvelope],
            error_mapper=upload_media_error_mapper,
            request_options=request_options,
        )
