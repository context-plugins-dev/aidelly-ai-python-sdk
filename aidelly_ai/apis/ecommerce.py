from __future__ import annotations

from uuid import UUID

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.connect_ecommerce_store_error import ConnectEcommerceStoreErrorBody, connect_ecommerce_store_error_mapper
from ..errors.disconnect_ecommerce_store_error import (
    DisconnectEcommerceStoreErrorBody,
    disconnect_ecommerce_store_error_mapper,
)
from ..errors.get_ecommerce_store_error import GetEcommerceStoreErrorBody, get_ecommerce_store_error_mapper
from ..errors.list_ecommerce_stores_error import ListEcommerceStoresErrorBody, list_ecommerce_stores_error_mapper
from ..models.connect_ecommerce_store_request import ConnectEcommerceStoreRequest, ConnectEcommerceStoreRequestDict
from ..models.ecommerce_products_response import EcommerceProductsResponse
from ..models.ecommerce_stores_response import EcommerceStoresResponse
from ..models.ecommerce_stores_response_disconnect_ecommerce_store import (
    EcommerceStoresResponseDisconnectEcommerceStore,
)
from ..models.ecommerce_stores_response_with_data_as_ecommerce_store import (
    EcommerceStoresResponseWithDataAsEcommerceStore,
)
from ..models.ecommerce_stores_sync_response import EcommerceStoresSyncResponse
from ..server.server import Server


class Ecommerce:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EcommerceWithRawResponse(client, server, auth)

    def connect_ecommerce_store(
        self,
        idempotency_key: str,
        body: ConnectEcommerceStoreRequest | ConnectEcommerceStoreRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcommerceStoresResponseWithDataAsEcommerceStore:
        """Public API preview. Verifies credentials against the provider, persists the connection, and kicks off the
        initial product sync. Credentials are discriminated on ``provider`` — current Shopify apps use a Client ID +
        Client secret, legacy Shopify apps may use an access token, WooCommerce needs consumer key+secret, and Etsy/Wix
        use OAuth tokens.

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
            Store connected; initial sync queued

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key exceeded allowed request throughput ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.connect_ecommerce_store(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def disconnect_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcommerceStoresResponseDisconnectEcommerceStore:
        """Public API preview. Revokes the stored credential and stops future syncs. Already-imported products stay
        available so previously scheduled posts don't break.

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
            Disconnected

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.disconnect_ecommerce_store(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def get_ecommerce_store(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcommerceStoresResponseWithDataAsEcommerceStore:
        """Read one connected e-commerce store by id. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Store detail

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.get_ecommerce_store(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_ecommerce_products(
        self,
        *,
        store_id: UUID | None = None,
        q: str | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcommerceProductsResponse:
        """Public API preview. Returns active products from the workspace's connected stores. Filter by store id, search
        by title or SKU.

        Args:
            store_id: Value sent with the request.
            q: Title / SKU substring search.
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Product list

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_ecommerce_products(
                store_id=store_id,
                q=q,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def list_ecommerce_stores(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> EcommerceStoresResponse:
        """Public API preview. Returns Shopify, WooCommerce, Etsy, and Wix connections scoped to the current workspace.
        Route handler ships in a follow-up release; today this is available at /api/ecommerce/stores.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of connected stores

        Raises:
            ApiError: API key missing, invalid, or expired API key exceeded allowed request throughput ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_ecommerce_stores(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def sync_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcommerceStoresSyncResponse:
        """Public API preview. Incremental sync — Aidelly only fetches what changed since the last sync. Large catalogs
        stream in the background without blocking the response.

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
            Sync queued

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.sync_ecommerce_store(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EcommerceWithRawResponse:
        return self._with_raw_response


class AsyncEcommerce:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEcommerceWithRawResponse(client, server, auth)

    async def connect_ecommerce_store(
        self,
        idempotency_key: str,
        body: ConnectEcommerceStoreRequest | ConnectEcommerceStoreRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcommerceStoresResponseWithDataAsEcommerceStore:
        """Public API preview. Verifies credentials against the provider, persists the connection, and kicks off the
        initial product sync. Credentials are discriminated on ``provider`` — current Shopify apps use a Client ID +
        Client secret, legacy Shopify apps may use an access token, WooCommerce needs consumer key+secret, and Etsy/Wix
        use OAuth tokens.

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
            Store connected; initial sync queued

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key exceeded allowed request throughput ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.connect_ecommerce_store(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def disconnect_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcommerceStoresResponseDisconnectEcommerceStore:
        """Public API preview. Revokes the stored credential and stops future syncs. Already-imported products stay
        available so previously scheduled posts don't break.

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
            Disconnected

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.disconnect_ecommerce_store(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def get_ecommerce_store(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcommerceStoresResponseWithDataAsEcommerceStore:
        """Read one connected e-commerce store by id. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Store detail

        Raises:
            ApiError: Resource not found ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ecommerce_store(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_ecommerce_products(
        self,
        *,
        store_id: UUID | None = None,
        q: str | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcommerceProductsResponse:
        """Public API preview. Returns active products from the workspace's connected stores. Filter by store id, search
        by title or SKU.

        Args:
            store_id: Value sent with the request.
            q: Title / SKU substring search.
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Product list

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_ecommerce_products(
                store_id=store_id,
                q=q,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def list_ecommerce_stores(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EcommerceStoresResponse:
        """Public API preview. Returns Shopify, WooCommerce, Etsy, and Wix connections scoped to the current workspace.
        Route handler ships in a follow-up release; today this is available at /api/ecommerce/stores.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of connected stores

        Raises:
            ApiError: API key missing, invalid, or expired API key exceeded allowed request throughput ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ecommerce_stores(
                x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def sync_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcommerceStoresSyncResponse:
        """Public API preview. Incremental sync — Aidelly only fetches what changed since the last sync. Large catalogs
        stream in the background without blocking the response.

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
            Sync queued

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.sync_ecommerce_store(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEcommerceWithRawResponse:
        return self._with_raw_response


class EcommerceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def connect_ecommerce_store(
        self,
        idempotency_key: str,
        body: ConnectEcommerceStoreRequest | ConnectEcommerceStoreRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresResponseWithDataAsEcommerceStore, ConnectEcommerceStoreErrorBody]:
        """Public API preview. Verifies credentials against the provider, persists the connection, and kicks off the
        initial product sync. Credentials are discriminated on ``provider`` — current Shopify apps use a Client ID +
        Client secret, legacy Shopify apps may use an access token, WooCommerce needs consumer key+secret, and Etsy/Wix
        use OAuth tokens.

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
            url_template=self._server.default("/ecommerce/stores"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ConnectEcommerceStoreRequest | ConnectEcommerceStoreRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EcommerceStoresResponseWithDataAsEcommerceStore],
            error_mapper=connect_ecommerce_store_error_mapper,
            request_options=request_options,
        )

    def disconnect_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresResponseDisconnectEcommerceStore, DisconnectEcommerceStoreErrorBody]:
        """Public API preview. Revokes the stored credential and stops future syncs. Already-imported products stay
        available so previously scheduled posts don't break.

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
            url_template=self._server.default("/ecommerce/stores/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EcommerceStoresResponseDisconnectEcommerceStore],
            error_mapper=disconnect_ecommerce_store_error_mapper,
            request_options=request_options,
        )

    def get_ecommerce_store(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresResponseWithDataAsEcommerceStore, GetEcommerceStoreErrorBody]:
        """Read one connected e-commerce store by id. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecommerce/stores/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EcommerceStoresResponseWithDataAsEcommerceStore],
            error_mapper=get_ecommerce_store_error_mapper,
            request_options=request_options,
        )

    def list_ecommerce_products(
        self,
        *,
        store_id: UUID | None = None,
        q: str | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceProductsResponse, RawError]:
        """Public API preview. Returns active products from the workspace's connected stores. Filter by store id, search
        by title or SKU.

        Args:
            store_id: Value sent with the request.
            q: Title / SKU substring search.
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
            url_template=self._server.default("/ecommerce/products"),
            query_params=[
                param[UUID | None]("store_id", store_id),
                param[str | None]("q", q),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EcommerceProductsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_ecommerce_stores(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EcommerceStoresResponse, ListEcommerceStoresErrorBody]:
        """Public API preview. Returns Shopify, WooCommerce, Etsy, and Wix connections scoped to the current workspace.
        Route handler ships in a follow-up release; today this is available at /api/ecommerce/stores.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecommerce/stores"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EcommerceStoresResponse],
            error_mapper=list_ecommerce_stores_error_mapper,
            request_options=request_options,
        )

    def sync_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresSyncResponse, RawError]:
        """Public API preview. Incremental sync — Aidelly only fetches what changed since the last sync. Large catalogs
        stream in the background without blocking the response.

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
            http_method="POST",
            url_template=self._server.default("/ecommerce/stores/{id}/sync"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EcommerceStoresSyncResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncEcommerceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def connect_ecommerce_store(
        self,
        idempotency_key: str,
        body: ConnectEcommerceStoreRequest | ConnectEcommerceStoreRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresResponseWithDataAsEcommerceStore, ConnectEcommerceStoreErrorBody]:
        """Public API preview. Verifies credentials against the provider, persists the connection, and kicks off the
        initial product sync. Credentials are discriminated on ``provider`` — current Shopify apps use a Client ID +
        Client secret, legacy Shopify apps may use an access token, WooCommerce needs consumer key+secret, and Etsy/Wix
        use OAuth tokens.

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
            url_template=self._server.default("/ecommerce/stores"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[ConnectEcommerceStoreRequest | ConnectEcommerceStoreRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EcommerceStoresResponseWithDataAsEcommerceStore],
            error_mapper=connect_ecommerce_store_error_mapper,
            request_options=request_options,
        )

    async def disconnect_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresResponseDisconnectEcommerceStore, DisconnectEcommerceStoreErrorBody]:
        """Public API preview. Revokes the stored credential and stops future syncs. Already-imported products stay
        available so previously scheduled posts don't break.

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
            url_template=self._server.default("/ecommerce/stores/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EcommerceStoresResponseDisconnectEcommerceStore],
            error_mapper=disconnect_ecommerce_store_error_mapper,
            request_options=request_options,
        )

    async def get_ecommerce_store(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresResponseWithDataAsEcommerceStore, GetEcommerceStoreErrorBody]:
        """Read one connected e-commerce store by id. Read-only.

        Args:
            id_: Value sent with the request.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecommerce/stores/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EcommerceStoresResponseWithDataAsEcommerceStore],
            error_mapper=get_ecommerce_store_error_mapper,
            request_options=request_options,
        )

    async def list_ecommerce_products(
        self,
        *,
        store_id: UUID | None = None,
        q: str | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceProductsResponse, RawError]:
        """Public API preview. Returns active products from the workspace's connected stores. Filter by store id, search
        by title or SKU.

        Args:
            store_id: Value sent with the request.
            q: Title / SKU substring search.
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
            url_template=self._server.default("/ecommerce/products"),
            query_params=[
                param[UUID | None]("store_id", store_id),
                param[str | None]("q", q),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EcommerceProductsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_ecommerce_stores(
        self, *, x_aidelly_workspace_id: UUID | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EcommerceStoresResponse, ListEcommerceStoresErrorBody]:
        """Public API preview. Returns Shopify, WooCommerce, Etsy, and Wix connections scoped to the current workspace.
        Route handler ships in a follow-up release; today this is available at /api/ecommerce/stores.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecommerce/stores"),
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EcommerceStoresResponse],
            error_mapper=list_ecommerce_stores_error_mapper,
            request_options=request_options,
        )

    async def sync_ecommerce_store(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcommerceStoresSyncResponse, RawError]:
        """Public API preview. Incremental sync — Aidelly only fetches what changed since the last sync. Large catalogs
        stream in the background without blocking the response.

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
            http_method="POST",
            url_template=self._server.default("/ecommerce/stores/{id}/sync"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EcommerceStoresSyncResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
