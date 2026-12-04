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
from ..errors.create_draft_error import CreateDraftErrorBody, create_draft_error_mapper
from ..errors.delete_draft_error import DeleteDraftErrorBody, delete_draft_error_mapper
from ..errors.get_draft_error import GetDraftErrorBody, get_draft_error_mapper
from ..errors.list_drafts_error import ListDraftsErrorBody, list_drafts_error_mapper
from ..errors.update_draft_error import UpdateDraftErrorBody, update_draft_error_mapper
from ..models.draft_envelope import DraftEnvelope
from ..models.draft_list_envelope import DraftListEnvelope
from ..models.drafts_request import DraftsRequest, DraftsRequestDict
from ..models.drafts_request_update_draft import DraftsRequestUpdateDraft, DraftsRequestUpdateDraftDict
from ..models.generic_delete_response import GenericDeleteResponse
from ..server.server import Server


class Drafts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DraftsWithRawResponse(client, server, auth)

    def create_draft(
        self,
        idempotency_key: str,
        body: DraftsRequest | DraftsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DraftEnvelope:
        """Creates a new draft in the workspace. Drafts are never published. The ``draft_planned_for`` field is optional
        and positions the draft on the content calendar without scheduling it.

        Existing API keys need the new ``drafts:write`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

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
            Draft created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_draft(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def delete_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenericDeleteResponse:
        """Deletes a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Draft deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_draft(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def get_draft(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DraftEnvelope:
        """Retrieves a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Draft retrieved

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_draft(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_drafts(
        self,
        *,
        platform: str | None = None,
        limit: int | None = 25,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DraftListEnvelope:
        """Returns drafts in the workspace with optional filtering by platform. Drafts are work-in-progress content that
        never publish; they exist solely for planning and editing. Use offset pagination (limit ≤ 100, default 25).

        Existing API keys need the new ``drafts:read`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

        Filters:
        - ``platform``: Single platform name to filter by (e.g., "twitter").
        - ``limit``: Page size (1–100, default 25).
        - ``offset``: Pagination offset (≥ 0, default 0).

        Args:
            platform: Platform name to filter by (e.g., "twitter", "instagram").
            limit: Page size (1–100).
            offset: Pagination offset (≥ 0).
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Draft list with pagination

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_drafts(
                platform=platform,
                limit=limit,
                offset=offset,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def update_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DraftsRequestUpdateDraft | DraftsRequestUpdateDraftDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DraftEnvelope:
        """Updates an existing draft. All fields are optional; unset fields are unchanged. Setting ``draft_planned_for``
        to null clears the planned date.

        Drafts are never published, even when updated.

        Args:
            id_: Draft ID.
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
            Draft updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_draft(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> DraftsWithRawResponse:
        return self._with_raw_response


class AsyncDrafts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDraftsWithRawResponse(client, server, auth)

    async def create_draft(
        self,
        idempotency_key: str,
        body: DraftsRequest | DraftsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DraftEnvelope:
        """Creates a new draft in the workspace. Drafts are never published. The ``draft_planned_for`` field is optional
        and positions the draft on the content calendar without scheduling it.

        Existing API keys need the new ``drafts:write`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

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
            Draft created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_draft(
                idempotency_key, body, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def delete_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenericDeleteResponse:
        """Deletes a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Draft deleted

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_draft(
                id_, idempotency_key, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def get_draft(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DraftEnvelope:
        """Retrieves a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Draft retrieved

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_draft(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_drafts(
        self,
        *,
        platform: str | None = None,
        limit: int | None = 25,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DraftListEnvelope:
        """Returns drafts in the workspace with optional filtering by platform. Drafts are work-in-progress content that
        never publish; they exist solely for planning and editing. Use offset pagination (limit ≤ 100, default 25).

        Existing API keys need the new ``drafts:read`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

        Filters:
        - ``platform``: Single platform name to filter by (e.g., "twitter").
        - ``limit``: Page size (1–100, default 25).
        - ``offset``: Pagination offset (≥ 0, default 0).

        Args:
            platform: Platform name to filter by (e.g., "twitter", "instagram").
            limit: Page size (1–100).
            offset: Pagination offset (≥ 0).
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Draft list with pagination

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_drafts(
                platform=platform,
                limit=limit,
                offset=offset,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def update_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DraftsRequestUpdateDraft | DraftsRequestUpdateDraftDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DraftEnvelope:
        """Updates an existing draft. All fields are optional; unset fields are unchanged. Setting ``draft_planned_for``
        to null clears the planned date.

        Drafts are never published, even when updated.

        Args:
            id_: Draft ID.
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
            Draft updated

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_draft(
                id_,
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDraftsWithRawResponse:
        return self._with_raw_response


class DraftsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_draft(
        self,
        idempotency_key: str,
        body: DraftsRequest | DraftsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftEnvelope, CreateDraftErrorBody]:
        """Creates a new draft in the workspace. Drafts are never published. The ``draft_planned_for`` field is optional
        and positions the draft on the content calendar without scheduling it.

        Existing API keys need the new ``drafts:write`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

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
            url_template=self._server.default("/drafts"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DraftsRequest | DraftsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[DraftEnvelope],
            error_mapper=create_draft_error_mapper,
            request_options=request_options,
        )

    def delete_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericDeleteResponse, DeleteDraftErrorBody]:
        """Deletes a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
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
            url_template=self._server.default("/drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[GenericDeleteResponse],
            error_mapper=delete_draft_error_mapper,
            request_options=request_options,
        )

    def get_draft(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftEnvelope, GetDraftErrorBody]:
        """Retrieves a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[DraftEnvelope],
            error_mapper=get_draft_error_mapper,
            request_options=request_options,
        )

    def list_drafts(
        self,
        *,
        platform: str | None = None,
        limit: int | None = 25,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftListEnvelope, ListDraftsErrorBody]:
        """Returns drafts in the workspace with optional filtering by platform. Drafts are work-in-progress content that
        never publish; they exist solely for planning and editing. Use offset pagination (limit ≤ 100, default 25).

        Existing API keys need the new ``drafts:read`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

        Filters:
        - ``platform``: Single platform name to filter by (e.g., "twitter").
        - ``limit``: Page size (1–100, default 25).
        - ``offset``: Pagination offset (≥ 0, default 0).

        Args:
            platform: Platform name to filter by (e.g., "twitter", "instagram").
            limit: Page size (1–100).
            offset: Pagination offset (≥ 0).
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
            url_template=self._server.default("/drafts"),
            query_params=[
                param[str | None]("platform", platform),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[DraftListEnvelope],
            error_mapper=list_drafts_error_mapper,
            request_options=request_options,
        )

    def update_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DraftsRequestUpdateDraft | DraftsRequestUpdateDraftDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftEnvelope, UpdateDraftErrorBody]:
        """Updates an existing draft. All fields are optional; unset fields are unchanged. Setting ``draft_planned_for``
        to null clears the planned date.

        Drafts are never published, even when updated.

        Args:
            id_: Draft ID.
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
            url_template=self._server.default("/drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DraftsRequestUpdateDraft | DraftsRequestUpdateDraftDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[DraftEnvelope],
            error_mapper=update_draft_error_mapper,
            request_options=request_options,
        )


class AsyncDraftsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_draft(
        self,
        idempotency_key: str,
        body: DraftsRequest | DraftsRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftEnvelope, CreateDraftErrorBody]:
        """Creates a new draft in the workspace. Drafts are never published. The ``draft_planned_for`` field is optional
        and positions the draft on the content calendar without scheduling it.

        Existing API keys need the new ``drafts:write`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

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
            url_template=self._server.default("/drafts"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DraftsRequest | DraftsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[DraftEnvelope],
            error_mapper=create_draft_error_mapper,
            request_options=request_options,
        )

    async def delete_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenericDeleteResponse, DeleteDraftErrorBody]:
        """Deletes a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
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
            url_template=self._server.default("/drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[GenericDeleteResponse],
            error_mapper=delete_draft_error_mapper,
            request_options=request_options,
        )

    async def get_draft(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftEnvelope, GetDraftErrorBody]:
        """Retrieves a draft by ID. Returns 404 if the draft does not exist or belongs to a different workspace.

        Args:
            id_: Draft ID.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[DraftEnvelope],
            error_mapper=get_draft_error_mapper,
            request_options=request_options,
        )

    async def list_drafts(
        self,
        *,
        platform: str | None = None,
        limit: int | None = 25,
        offset: int | None = 0,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftListEnvelope, ListDraftsErrorBody]:
        """Returns drafts in the workspace with optional filtering by platform. Drafts are work-in-progress content that
        never publish; they exist solely for planning and editing. Use offset pagination (limit ≤ 100, default 25).

        Existing API keys need the new ``drafts:read`` scope added to gain draft access; no implicit grant occurs when
        new scopes are added to the registry.

        Filters:
        - ``platform``: Single platform name to filter by (e.g., "twitter").
        - ``limit``: Page size (1–100, default 25).
        - ``offset``: Pagination offset (≥ 0, default 0).

        Args:
            platform: Platform name to filter by (e.g., "twitter", "instagram").
            limit: Page size (1–100).
            offset: Pagination offset (≥ 0).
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
            url_template=self._server.default("/drafts"),
            query_params=[
                param[str | None]("platform", platform),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[DraftListEnvelope],
            error_mapper=list_drafts_error_mapper,
            request_options=request_options,
        )

    async def update_draft(
        self,
        id_: UUID,
        idempotency_key: str,
        body: DraftsRequestUpdateDraft | DraftsRequestUpdateDraftDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DraftEnvelope, UpdateDraftErrorBody]:
        """Updates an existing draft. All fields are optional; unset fields are unchanged. Setting ``draft_planned_for``
        to null clears the planned date.

        Drafts are never published, even when updated.

        Args:
            id_: Draft ID.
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
            url_template=self._server.default("/drafts/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[DraftsRequestUpdateDraft | DraftsRequestUpdateDraftDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[DraftEnvelope],
            error_mapper=update_draft_error_mapper,
            request_options=request_options,
        )
