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
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_white_label_config_error import GetWhiteLabelConfigErrorBody, get_white_label_config_error_mapper
from ..errors.update_white_label_config_error import (
    UpdateWhiteLabelConfigErrorBody,
    update_white_label_config_error_mapper,
)
from ..models.white_label_config_envelope import WhiteLabelConfigEnvelope
from ..models.white_label_request import WhiteLabelRequest, WhiteLabelRequestDict
from ..server.server import Server


class WhiteLabel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WhiteLabelWithRawResponse(client, server, auth)

    def get_white_label_config(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> WhiteLabelConfigEnvelope:
        """Returns the current white-label branding configuration for an agency, including logo URLs, colors, domain
        verification status, and DNS instructions.

        Domain verification status and DNS instructions are read-only here; to change the domain, use the in-app domain
        verification flow which handles DNS challenges.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            White-label configuration

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.get_white_label_config(request_options=request_options))

    def update_white_label_config(
        self,
        idempotency_key: str,
        body: WhiteLabelRequest | WhiteLabelRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WhiteLabelConfigEnvelope:
        """Update the agency's white-label branding, email settings, and visibility toggles. Returns the updated
        configuration with the current domain status. Custom domains are changed and verified in the Aidelly app, which
        validates domain ownership. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            White-label configuration updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.update_white_label_config(idempotency_key, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> WhiteLabelWithRawResponse:
        return self._with_raw_response


class AsyncWhiteLabel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWhiteLabelWithRawResponse(client, server, auth)

    async def get_white_label_config(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WhiteLabelConfigEnvelope:
        """Returns the current white-label branding configuration for an agency, including logo URLs, colors, domain
        verification status, and DNS instructions.

        Domain verification status and DNS instructions are read-only here; to change the domain, use the in-app domain
        verification flow which handles DNS challenges.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            White-label configuration

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.get_white_label_config(request_options=request_options))

    async def update_white_label_config(
        self,
        idempotency_key: str,
        body: WhiteLabelRequest | WhiteLabelRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WhiteLabelConfigEnvelope:
        """Update the agency's white-label branding, email settings, and visibility toggles. Returns the updated
        configuration with the current domain status. Custom domains are changed and verified in the Aidelly app, which
        validates domain ownership. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            White-label configuration updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.update_white_label_config(
                idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWhiteLabelWithRawResponse:
        return self._with_raw_response


class WhiteLabelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_white_label_config(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WhiteLabelConfigEnvelope, GetWhiteLabelConfigErrorBody]:
        """Returns the current white-label branding configuration for an agency, including logo URLs, colors, domain
        verification status, and DNS instructions.

        Domain verification status and DNS instructions are read-only here; to change the domain, use the in-app domain
        verification flow which handles DNS challenges.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/white-label"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WhiteLabelConfigEnvelope],
            error_mapper=get_white_label_config_error_mapper,
            request_options=request_options,
        )

    def update_white_label_config(
        self,
        idempotency_key: str,
        body: WhiteLabelRequest | WhiteLabelRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WhiteLabelConfigEnvelope, UpdateWhiteLabelConfigErrorBody]:
        """Update the agency's white-label branding, email settings, and visibility toggles. Returns the updated
        configuration with the current domain status. Custom domains are changed and verified in the Aidelly app, which
        validates domain ownership. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/white-label"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WhiteLabelRequest | WhiteLabelRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WhiteLabelConfigEnvelope],
            error_mapper=update_white_label_config_error_mapper,
            request_options=request_options,
        )


class AsyncWhiteLabelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_white_label_config(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WhiteLabelConfigEnvelope, GetWhiteLabelConfigErrorBody]:
        """Returns the current white-label branding configuration for an agency, including logo URLs, colors, domain
        verification status, and DNS instructions.

        Domain verification status and DNS instructions are read-only here; to change the domain, use the in-app domain
        verification flow which handles DNS challenges.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/white-label"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WhiteLabelConfigEnvelope],
            error_mapper=get_white_label_config_error_mapper,
            request_options=request_options,
        )

    async def update_white_label_config(
        self,
        idempotency_key: str,
        body: WhiteLabelRequest | WhiteLabelRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WhiteLabelConfigEnvelope, UpdateWhiteLabelConfigErrorBody]:
        """Update the agency's white-label branding, email settings, and visibility toggles. Returns the updated
        configuration with the current domain status. Custom domains are changed and verified in the Aidelly app, which
        validates domain ownership. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/white-label"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[WhiteLabelRequest | WhiteLabelRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WhiteLabelConfigEnvelope],
            error_mapper=update_white_label_config_error_mapper,
            request_options=request_options,
        )
