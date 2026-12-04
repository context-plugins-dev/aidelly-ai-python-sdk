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
from ..errors.list_accounts_error import ListAccountsErrorBody, list_accounts_error_mapper
from ..errors.list_connection_attempts_error import (
    ListConnectionAttemptsErrorBody,
    list_connection_attempts_error_mapper,
)
from ..errors.list_pinterest_boards_error import ListPinterestBoardsErrorBody, list_pinterest_boards_error_mapper
from ..models.accounts_envelope import AccountsEnvelope
from ..models.accounts_pinterest_boards_response import AccountsPinterestBoardsResponse
from ..models.connection_attempts_response import ConnectionAttemptsResponse
from ..models.enums.outcome import OutcomeOrStr
from ..server.server import Server


class Accounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountsWithRawResponse(client, server, auth)

    def list_accounts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountsEnvelope:
        """Returns a flat list of every postable account the authenticated user has connected, including sub-accounts
        such as Facebook Pages, Instagram Business accounts, and LinkedIn company pages.

        Use the ``id`` field from each account as the ``account_id`` when creating a post to target that specific
        account. If ``account_id`` is omitted from a post request, the default account for that platform is used.

        **Account types returned per platform:**
        - **facebook** — one entry per Facebook Page (``account_type: page``)
        - **instagram** — one entry per Instagram Business account (``account_type: business``)
        - **linkedin** — one entry for the personal profile (``account_type: personal``) + one per company page
            (``account_type: company``)
        - **google_business** — one entry per Google Business Profile location (``account_type: location``); the ``id``
            is the full ``accounts/{accountId}/locations/{locationId}`` resource name
        - **bluesky / threads / pinterest / tiktok / twitter / youtube / mastodon** — one entry per connection
            (``account_type: personal``). For ``mastodon``, ``instance_url`` identifies the federated instance the
            account lives on.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing postable accounts).
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accounts list

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_accounts(
                x_aidelly_workspace_id, x_aidelly_brand_id=x_aidelly_brand_id, request_options=request_options
            ),
        )

    def list_connection_attempts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        limit: int | None = 50,
        outcome: OutcomeOrStr | None = None,
        cursor: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConnectionAttemptsResponse:
        """Returns recent social-connect (OAuth) attempts recorded for the workspace, newest first — including the ones
        that FAILED. Use it to see why a client's "Connect account" flow did not produce a connection.

        Each attempt records the platform, who initiated it, whether it succeeded, and the provider or Aidelly error
        code when it did not.

        **Visibility:** a key belonging to the workspace's billing owner sees every attempt in the workspace. Any other
        member's key sees only the attempts that member initiated.

        Attempts are best-effort telemetry: they are recorded outside the connect flow and are never used to decide
        whether a connection exists. Query ``/accounts`` for the authoritative list of connected accounts.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing connection attempts).
            limit: Maximum attempts to return (newest first).
            outcome: Return only attempts with this outcome.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Connection attempt list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_connection_attempts(
                x_aidelly_workspace_id,
                limit=limit,
                outcome=outcome,
                cursor=cursor,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def list_pinterest_boards(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        page_size: int | None = 50,
        bookmark: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountsPinterestBoardsResponse:
        """Returns sanitized boards from the active Pinterest connection. Use a returned board ``id`` as
        ``content.platform_specific.board_id`` when creating a Pinterest post. When ``board_id`` is omitted on create,
        Aidelly may also use a board saved on the connected account or workspace/user posting defaults (see Pinterest
        ``platform_specific``).

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing Pinterest boards).
            page_size: Value sent with the request.
            bookmark: Value sent with the request.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pinterest board list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired Resource not found API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_pinterest_boards(
                x_aidelly_workspace_id,
                page_size=page_size,
                bookmark=bookmark,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AccountsWithRawResponse:
        return self._with_raw_response


class AsyncAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountsWithRawResponse(client, server, auth)

    async def list_accounts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountsEnvelope:
        """Returns a flat list of every postable account the authenticated user has connected, including sub-accounts
        such as Facebook Pages, Instagram Business accounts, and LinkedIn company pages.

        Use the ``id`` field from each account as the ``account_id`` when creating a post to target that specific
        account. If ``account_id`` is omitted from a post request, the default account for that platform is used.

        **Account types returned per platform:**
        - **facebook** — one entry per Facebook Page (``account_type: page``)
        - **instagram** — one entry per Instagram Business account (``account_type: business``)
        - **linkedin** — one entry for the personal profile (``account_type: personal``) + one per company page
            (``account_type: company``)
        - **google_business** — one entry per Google Business Profile location (``account_type: location``); the ``id``
            is the full ``accounts/{accountId}/locations/{locationId}`` resource name
        - **bluesky / threads / pinterest / tiktok / twitter / youtube / mastodon** — one entry per connection
            (``account_type: personal``). For ``mastodon``, ``instance_url`` identifies the federated instance the
            account lives on.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing postable accounts).
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accounts list

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_accounts(
                x_aidelly_workspace_id, x_aidelly_brand_id=x_aidelly_brand_id, request_options=request_options
            ),
        )

    async def list_connection_attempts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        limit: int | None = 50,
        outcome: OutcomeOrStr | None = None,
        cursor: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConnectionAttemptsResponse:
        """Returns recent social-connect (OAuth) attempts recorded for the workspace, newest first — including the ones
        that FAILED. Use it to see why a client's "Connect account" flow did not produce a connection.

        Each attempt records the platform, who initiated it, whether it succeeded, and the provider or Aidelly error
        code when it did not.

        **Visibility:** a key belonging to the workspace's billing owner sees every attempt in the workspace. Any other
        member's key sees only the attempts that member initiated.

        Attempts are best-effort telemetry: they are recorded outside the connect flow and are never used to decide
        whether a connection exists. Query ``/accounts`` for the authoritative list of connected accounts.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing connection attempts).
            limit: Maximum attempts to return (newest first).
            outcome: Return only attempts with this outcome.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Connection attempt list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_connection_attempts(
                x_aidelly_workspace_id,
                limit=limit,
                outcome=outcome,
                cursor=cursor,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def list_pinterest_boards(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        page_size: int | None = 50,
        bookmark: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountsPinterestBoardsResponse:
        """Returns sanitized boards from the active Pinterest connection. Use a returned board ``id`` as
        ``content.platform_specific.board_id`` when creating a Pinterest post. When ``board_id`` is omitted on create,
        Aidelly may also use a board saved on the connected account or workspace/user posting defaults (see Pinterest
        ``platform_specific``).

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing Pinterest boards).
            page_size: Value sent with the request.
            bookmark: Value sent with the request.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pinterest board list

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired Resource not found API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_pinterest_boards(
                x_aidelly_workspace_id,
                page_size=page_size,
                bookmark=bookmark,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccountsWithRawResponse:
        return self._with_raw_response


class AccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_accounts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsEnvelope, ListAccountsErrorBody]:
        """Returns a flat list of every postable account the authenticated user has connected, including sub-accounts
        such as Facebook Pages, Instagram Business accounts, and LinkedIn company pages.

        Use the ``id`` field from each account as the ``account_id`` when creating a post to target that specific
        account. If ``account_id`` is omitted from a post request, the default account for that platform is used.

        **Account types returned per platform:**
        - **facebook** — one entry per Facebook Page (``account_type: page``)
        - **instagram** — one entry per Instagram Business account (``account_type: business``)
        - **linkedin** — one entry for the personal profile (``account_type: personal``) + one per company page
            (``account_type: company``)
        - **google_business** — one entry per Google Business Profile location (``account_type: location``); the ``id``
            is the full ``accounts/{accountId}/locations/{locationId}`` resource name
        - **bluesky / threads / pinterest / tiktok / twitter / youtube / mastodon** — one entry per connection
            (``account_type: personal``). For ``mastodon``, ``instance_url`` identifies the federated instance the
            account lives on.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing postable accounts).
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts"),
            headers=[
                param[UUID]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[AccountsEnvelope],
            error_mapper=list_accounts_error_mapper,
            request_options=request_options,
        )

    def list_connection_attempts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        limit: int | None = 50,
        outcome: OutcomeOrStr | None = None,
        cursor: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionAttemptsResponse, ListConnectionAttemptsErrorBody]:
        """Returns recent social-connect (OAuth) attempts recorded for the workspace, newest first — including the ones
        that FAILED. Use it to see why a client's "Connect account" flow did not produce a connection.

        Each attempt records the platform, who initiated it, whether it succeeded, and the provider or Aidelly error
        code when it did not.

        **Visibility:** a key belonging to the workspace's billing owner sees every attempt in the workspace. Any other
        member's key sees only the attempts that member initiated.

        Attempts are best-effort telemetry: they are recorded outside the connect flow and are never used to decide
        whether a connection exists. Query ``/accounts`` for the authoritative list of connected accounts.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing connection attempts).
            limit: Maximum attempts to return (newest first).
            outcome: Return only attempts with this outcome.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connection-attempts"),
            query_params=[
                param[int | None]("limit", limit),
                param[OutcomeOrStr | None]("outcome", outcome),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[UUID]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ConnectionAttemptsResponse],
            error_mapper=list_connection_attempts_error_mapper,
            request_options=request_options,
        )

    def list_pinterest_boards(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        page_size: int | None = 50,
        bookmark: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsPinterestBoardsResponse, ListPinterestBoardsErrorBody]:
        """Returns sanitized boards from the active Pinterest connection. Use a returned board ``id`` as
        ``content.platform_specific.board_id`` when creating a Pinterest post. When ``board_id`` is omitted on create,
        Aidelly may also use a board saved on the connected account or workspace/user posting defaults (see Pinterest
        ``platform_specific``).

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing Pinterest boards).
            page_size: Value sent with the request.
            bookmark: Value sent with the request.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts/pinterest/boards"),
            query_params=[param[int | None]("page_size", page_size), param[str | None]("bookmark", bookmark)],
            headers=[
                param[UUID]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[AccountsPinterestBoardsResponse],
            error_mapper=list_pinterest_boards_error_mapper,
            request_options=request_options,
        )


class AsyncAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_accounts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsEnvelope, ListAccountsErrorBody]:
        """Returns a flat list of every postable account the authenticated user has connected, including sub-accounts
        such as Facebook Pages, Instagram Business accounts, and LinkedIn company pages.

        Use the ``id`` field from each account as the ``account_id`` when creating a post to target that specific
        account. If ``account_id`` is omitted from a post request, the default account for that platform is used.

        **Account types returned per platform:**
        - **facebook** — one entry per Facebook Page (``account_type: page``)
        - **instagram** — one entry per Instagram Business account (``account_type: business``)
        - **linkedin** — one entry for the personal profile (``account_type: personal``) + one per company page
            (``account_type: company``)
        - **google_business** — one entry per Google Business Profile location (``account_type: location``); the ``id``
            is the full ``accounts/{accountId}/locations/{locationId}`` resource name
        - **bluesky / threads / pinterest / tiktok / twitter / youtube / mastodon** — one entry per connection
            (``account_type: personal``). For ``mastodon``, ``instance_url`` identifies the federated instance the
            account lives on.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing postable accounts).
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts"),
            headers=[
                param[UUID]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[AccountsEnvelope],
            error_mapper=list_accounts_error_mapper,
            request_options=request_options,
        )

    async def list_connection_attempts(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        limit: int | None = 50,
        outcome: OutcomeOrStr | None = None,
        cursor: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionAttemptsResponse, ListConnectionAttemptsErrorBody]:
        """Returns recent social-connect (OAuth) attempts recorded for the workspace, newest first — including the ones
        that FAILED. Use it to see why a client's "Connect account" flow did not produce a connection.

        Each attempt records the platform, who initiated it, whether it succeeded, and the provider or Aidelly error
        code when it did not.

        **Visibility:** a key belonging to the workspace's billing owner sees every attempt in the workspace. Any other
        member's key sees only the attempts that member initiated.

        Attempts are best-effort telemetry: they are recorded outside the connect flow and are never used to decide
        whether a connection exists. Query ``/accounts`` for the authoritative list of connected accounts.

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing connection attempts).
            limit: Maximum attempts to return (newest first).
            outcome: Return only attempts with this outcome.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connection-attempts"),
            query_params=[
                param[int | None]("limit", limit),
                param[OutcomeOrStr | None]("outcome", outcome),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[UUID]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ConnectionAttemptsResponse],
            error_mapper=list_connection_attempts_error_mapper,
            request_options=request_options,
        )

    async def list_pinterest_boards(
        self,
        x_aidelly_workspace_id: UUID,
        *,
        page_size: int | None = 50,
        bookmark: str | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsPinterestBoardsResponse, ListPinterestBoardsErrorBody]:
        """Returns sanitized boards from the active Pinterest connection. Use a returned board ``id`` as
        ``content.platform_specific.board_id`` when creating a Pinterest post. When ``board_id`` is omitted on create,
        Aidelly may also use a board saved on the connected account or workspace/user posting defaults (see Pinterest
        ``platform_specific``).

        Args:
            x_aidelly_workspace_id: Workspace ID (required for listing Pinterest boards).
            page_size: Value sent with the request.
            bookmark: Value sent with the request.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts/pinterest/boards"),
            query_params=[param[int | None]("page_size", page_size), param[str | None]("bookmark", bookmark)],
            headers=[
                param[UUID]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[AccountsPinterestBoardsResponse],
            error_mapper=list_pinterest_boards_error_mapper,
            request_options=request_options,
        )
