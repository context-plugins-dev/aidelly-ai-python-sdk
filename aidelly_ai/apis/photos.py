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
from ..errors.create_photo_error import CreatePhotoErrorBody, create_photo_error_mapper
from ..models.create_photo_request import CreatePhotoRequest, CreatePhotoRequestDict
from ..models.create_photo_response import CreatePhotoResponse
from ..server.server import Server


class Photos:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PhotosWithRawResponse(client, server, auth)

    def create_photo(
        self,
        idempotency_key: str,
        body: CreatePhotoRequest | CreatePhotoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePhotoResponse:
        """Upload a single photo to a connected social platform's gallery, separate from publishing a post. Distinct
        from ``/posts`` because photos and posts have different lifecycle semantics — a photo lives in the platform's
        gallery and persists independently of any post.

        **Supported platforms:**
        - ``google_business`` — uploads to a Google Business Profile location
        gallery. ``account_id`` is the location resource name (e.g. ``accounts/12345/locations/67890`` or the relative
        ``locations/67890``), and ``category`` controls where the photo lands on the listing.

        Photos uploaded as ``PROFILE`` / ``LOGO`` / ``COVER`` replace the location's identity photos. Other categories
        (EXTERIOR, INTERIOR, PRODUCT, MENU, etc.) append to the gallery.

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
            Photo uploaded.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed No connection for the requested
                platform. Idempotency key collision. API key exceeded allowed request throughput Unexpected server-side
                failure Upstream platform rejected the photo. ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.create_photo(idempotency_key, body, request_options=request_options))

    @property
    def with_raw_response(self) -> PhotosWithRawResponse:
        return self._with_raw_response


class AsyncPhotos:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPhotosWithRawResponse(client, server, auth)

    async def create_photo(
        self,
        idempotency_key: str,
        body: CreatePhotoRequest | CreatePhotoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePhotoResponse:
        """Upload a single photo to a connected social platform's gallery, separate from publishing a post. Distinct
        from ``/posts`` because photos and posts have different lifecycle semantics — a photo lives in the platform's
        gallery and persists independently of any post.

        **Supported platforms:**
        - ``google_business`` — uploads to a Google Business Profile location
        gallery. ``account_id`` is the location resource name (e.g. ``accounts/12345/locations/67890`` or the relative
        ``locations/67890``), and ``category`` controls where the photo lands on the listing.

        Photos uploaded as ``PROFILE`` / ``LOGO`` / ``COVER`` replace the location's identity photos. Other categories
        (EXTERIOR, INTERIOR, PRODUCT, MENU, etc.) append to the gallery.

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
            Photo uploaded.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed No connection for the requested
                platform. Idempotency key collision. API key exceeded allowed request throughput Unexpected server-side
                failure Upstream platform rejected the photo. ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_photo(idempotency_key, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPhotosWithRawResponse:
        return self._with_raw_response


class PhotosWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_photo(
        self,
        idempotency_key: str,
        body: CreatePhotoRequest | CreatePhotoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePhotoResponse, CreatePhotoErrorBody]:
        """Upload a single photo to a connected social platform's gallery, separate from publishing a post. Distinct
        from ``/posts`` because photos and posts have different lifecycle semantics — a photo lives in the platform's
        gallery and persists independently of any post.

        **Supported platforms:**
        - ``google_business`` — uploads to a Google Business Profile location
        gallery. ``account_id`` is the location resource name (e.g. ``accounts/12345/locations/67890`` or the relative
        ``locations/67890``), and ``category`` controls where the photo lands on the listing.

        Photos uploaded as ``PROFILE`` / ``LOGO`` / ``COVER`` replace the location's identity photos. Other categories
        (EXTERIOR, INTERIOR, PRODUCT, MENU, etc.) append to the gallery.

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
            url_template=self._server.default("/photos"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[CreatePhotoRequest | CreatePhotoRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[CreatePhotoResponse],
            error_mapper=create_photo_error_mapper,
            request_options=request_options,
        )


class AsyncPhotosWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_photo(
        self,
        idempotency_key: str,
        body: CreatePhotoRequest | CreatePhotoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePhotoResponse, CreatePhotoErrorBody]:
        """Upload a single photo to a connected social platform's gallery, separate from publishing a post. Distinct
        from ``/posts`` because photos and posts have different lifecycle semantics — a photo lives in the platform's
        gallery and persists independently of any post.

        **Supported platforms:**
        - ``google_business`` — uploads to a Google Business Profile location
        gallery. ``account_id`` is the location resource name (e.g. ``accounts/12345/locations/67890`` or the relative
        ``locations/67890``), and ``category`` controls where the photo lands on the listing.

        Photos uploaded as ``PROFILE`` / ``LOGO`` / ``COVER`` replace the location's identity photos. Other categories
        (EXTERIOR, INTERIOR, PRODUCT, MENU, etc.) append to the gallery.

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
            url_template=self._server.default("/photos"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[CreatePhotoRequest | CreatePhotoRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[CreatePhotoResponse],
            error_mapper=create_photo_error_mapper,
            request_options=request_options,
        )
