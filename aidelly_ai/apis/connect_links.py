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
from ..errors.create_connect_link_error import CreateConnectLinkErrorBody, create_connect_link_error_mapper
from ..errors.list_connect_link_connections_error import (
    ListConnectLinkConnectionsErrorBody,
    list_connect_link_connections_error_mapper,
)
from ..errors.list_connect_links_error import ListConnectLinksErrorBody, list_connect_links_error_mapper
from ..errors.revoke_connect_link_error import RevokeConnectLinkErrorBody, revoke_connect_link_error_mapper
from ..errors.update_connect_link_error import UpdateConnectLinkErrorBody, update_connect_link_error_mapper
from ..models.connect_links_request import ConnectLinksRequest, ConnectLinksRequestDict
from ..models.connect_links_request_update_connect_link import (
    ConnectLinksRequestUpdateConnectLink,
    ConnectLinksRequestUpdateConnectLinkDict,
)
from ..models.generic_list_response import GenericListResponse
from ..models.generic_response import GenericResponse
from ..server.server import Server


class ConnectLinks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectLinksWithRawResponse(client, server, auth)

    def create_connect_link(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: ConnectLinksRequest | ConnectLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenericResponse:
        """Creates an OAuth connect link for the workspace. The raw URL is returned once; clients must store it. Only
        the hash is stored server-side.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            body: The request body.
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
            self._with_raw_response.create_connect_link(
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                body=body,
                request_options=request_options,
            ),
        )

    def list_connect_link_connections(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenericListResponse:
        """Returns the social connections created through this OAuth connect link, including platform, username, and
        connection timestamp.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic list envelope. Used by list endpoints whose item shape is described in the endpoint summary rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_connect_link_connections(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_connect_links(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GenericListResponse:
        """Returns the workspace's OAuth connect links, used to allow clients to connect social accounts without an
        Aidelly account.

        Args:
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
            self._with_raw_response.list_connect_links(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def revoke_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenericResponse:
        """Revokes an OAuth connect link, preventing further use. Existing connections remain in the audit log.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic success envelope. Used by endpoints whose response shape is defined by the route description rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.revoke_connect_link(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def update_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ConnectLinksRequestUpdateConnectLink | ConnectLinksRequestUpdateConnectLinkDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenericResponse:
        """Updates the title or enabled status of an OAuth connect link.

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
            Generic success envelope. Used by endpoints whose response shape is defined by the route description rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_connect_link(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ConnectLinksWithRawResponse:
        return self._with_raw_response


class AsyncConnectLinks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectLinksWithRawResponse(client, server, auth)

    async def create_connect_link(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: ConnectLinksRequest | ConnectLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenericResponse:
        """Creates an OAuth connect link for the workspace. The raw URL is returned once; clients must store it. Only
        the hash is stored server-side.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            body: The request body.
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
            await self._with_raw_response.create_connect_link(
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_connect_link_connections(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenericListResponse:
        """Returns the social connections created through this OAuth connect link, including platform, username, and
        connection timestamp.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic list envelope. Used by list endpoints whose item shape is described in the endpoint summary rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_connect_link_connections(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_connect_links(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GenericListResponse:
        """Returns the workspace's OAuth connect links, used to allow clients to connect social accounts without an
        Aidelly account.

        Args:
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
            await self._with_raw_response.list_connect_links(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def revoke_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenericResponse:
        """Revokes an OAuth connect link, preventing further use. Existing connections remain in the audit log.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic success envelope. Used by endpoints whose response shape is defined by the route description rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.revoke_connect_link(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def update_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ConnectLinksRequestUpdateConnectLink | ConnectLinksRequestUpdateConnectLinkDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenericResponse:
        """Updates the title or enabled status of an OAuth connect link.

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
            Generic success envelope. Used by endpoints whose response shape is defined by the route description rather
            than a top-level schema.

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_connect_link(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConnectLinksWithRawResponse:
        return self._with_raw_response


class ConnectLinksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connect_link(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: ConnectLinksRequest | ConnectLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponse, CreateConnectLinkErrorBody]:
        """Creates an OAuth connect link for the workspace. The raw URL is returned once; clients must store it. Only
        the hash is stored server-side.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connect-links"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ConnectLinksRequest | ConnectLinksRequestDict | None](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericResponse],
            error_mapper=create_connect_link_error_mapper,
            request_options=request_options,
        )

    def list_connect_link_connections(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericListResponse, ListConnectLinkConnectionsErrorBody]:
        """Returns the social connections created through this OAuth connect link, including platform, username, and
        connection timestamp.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-links/{id}/connections"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericListResponse],
            error_mapper=list_connect_link_connections_error_mapper,
            request_options=request_options,
        )

    def list_connect_links(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GenericListResponse, ListConnectLinksErrorBody]:
        """Returns the workspace's OAuth connect links, used to allow clients to connect social accounts without an
        Aidelly account.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-links"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericListResponse],
            error_mapper=list_connect_links_error_mapper,
            request_options=request_options,
        )

    def revoke_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponse, RevokeConnectLinkErrorBody]:
        """Revokes an OAuth connect link, preventing further use. Existing connections remain in the audit log.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/connect-links/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericResponse],
            error_mapper=revoke_connect_link_error_mapper,
            request_options=request_options,
        )

    def update_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ConnectLinksRequestUpdateConnectLink | ConnectLinksRequestUpdateConnectLinkDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponse, UpdateConnectLinkErrorBody]:
        """Updates the title or enabled status of an OAuth connect link.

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
            http_method="PATCH",
            url_template=self._server.default("/connect-links/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ConnectLinksRequestUpdateConnectLink | ConnectLinksRequestUpdateConnectLinkDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericResponse],
            error_mapper=update_connect_link_error_mapper,
            request_options=request_options,
        )


class AsyncConnectLinksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connect_link(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: ConnectLinksRequest | ConnectLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponse, CreateConnectLinkErrorBody]:
        """Creates an OAuth connect link for the workspace. The raw URL is returned once; clients must store it. Only
        the hash is stored server-side.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connect-links"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ConnectLinksRequest | ConnectLinksRequestDict | None](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericResponse],
            error_mapper=create_connect_link_error_mapper,
            request_options=request_options,
        )

    async def list_connect_link_connections(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericListResponse, ListConnectLinkConnectionsErrorBody]:
        """Returns the social connections created through this OAuth connect link, including platform, username, and
        connection timestamp.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-links/{id}/connections"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericListResponse],
            error_mapper=list_connect_link_connections_error_mapper,
            request_options=request_options,
        )

    async def list_connect_links(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GenericListResponse, ListConnectLinksErrorBody]:
        """Returns the workspace's OAuth connect links, used to allow clients to connect social accounts without an
        Aidelly account.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-links"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericListResponse],
            error_mapper=list_connect_links_error_mapper,
            request_options=request_options,
        )

    async def revoke_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponse, RevokeConnectLinkErrorBody]:
        """Revokes an OAuth connect link, preventing further use. Existing connections remain in the audit log.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/connect-links/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericResponse],
            error_mapper=revoke_connect_link_error_mapper,
            request_options=request_options,
        )

    async def update_connect_link(
        self,
        id_: UUID,
        idempotency_key: str,
        body: ConnectLinksRequestUpdateConnectLink | ConnectLinksRequestUpdateConnectLinkDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericResponse, UpdateConnectLinkErrorBody]:
        """Updates the title or enabled status of an OAuth connect link.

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
            http_method="PATCH",
            url_template=self._server.default("/connect-links/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ConnectLinksRequestUpdateConnectLink | ConnectLinksRequestUpdateConnectLinkDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericResponse],
            error_mapper=update_connect_link_error_mapper,
            request_options=request_options,
        )
