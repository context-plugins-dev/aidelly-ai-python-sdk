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
from ..errors.create_idea_error import CreateIdeaErrorBody, create_idea_error_mapper
from ..errors.list_ideas_error import ListIdeasErrorBody, list_ideas_error_mapper
from ..models.create_idea_request import CreateIdeaRequest, CreateIdeaRequestDict
from ..models.idea_envelope import IdeaEnvelope
from ..models.idea_list_envelope import IdeaListEnvelope
from ..server.server import Server


class Ideas:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdeasWithRawResponse(client, server, auth)

    def create_idea(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: CreateIdeaRequest | CreateIdeaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IdeaEnvelope:
        """Creates a blank idea, or seeds one from a writing prompt or trending topic. When ``initial_body`` (or
        ``seed_topic``) is provided, that text is stored as the idea's first timeline entry so the editor opens with
        something to build on.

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
            Idea envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_idea(
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                body=body,
                request_options=request_options,
            ),
        )

    def list_ideas(
        self,
        *,
        include_archived: bool | None = False,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IdeaListEnvelope:
        """Returns the workspace's idea cards, freshest first (pinned cards first). Each card includes the most recent
        entry preview, entry count, audio flag, and polish count. Requires a workspace-scoped API key or the
        ``X-Aidelly-Workspace-Id`` header.

        Args:
            include_archived: When ``true``, archived ideas are included in the response.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Idea list envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_ideas(
                include_archived=include_archived,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> IdeasWithRawResponse:
        return self._with_raw_response


class AsyncIdeas:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdeasWithRawResponse(client, server, auth)

    async def create_idea(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: CreateIdeaRequest | CreateIdeaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IdeaEnvelope:
        """Creates a blank idea, or seeds one from a writing prompt or trending topic. When ``initial_body`` (or
        ``seed_topic``) is provided, that text is stored as the idea's first timeline entry so the editor opens with
        something to build on.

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
            Idea envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_idea(
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_ideas(
        self,
        *,
        include_archived: bool | None = False,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IdeaListEnvelope:
        """Returns the workspace's idea cards, freshest first (pinned cards first). Each card includes the most recent
        entry preview, entry count, audio flag, and polish count. Requires a workspace-scoped API key or the
        ``X-Aidelly-Workspace-Id`` header.

        Args:
            include_archived: When ``true``, archived ideas are included in the response.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Idea list envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ideas(
                include_archived=include_archived,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIdeasWithRawResponse:
        return self._with_raw_response


class IdeasWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_idea(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: CreateIdeaRequest | CreateIdeaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IdeaEnvelope, CreateIdeaErrorBody]:
        """Creates a blank idea, or seeds one from a writing prompt or trending topic. When ``initial_body`` (or
        ``seed_topic``) is provided, that text is stored as the idea's first timeline entry so the editor opens with
        something to build on.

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
            url_template=self._server.default("/ideas"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[CreateIdeaRequest | CreateIdeaRequestDict | None](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[IdeaEnvelope],
            error_mapper=create_idea_error_mapper,
            request_options=request_options,
        )

    def list_ideas(
        self,
        *,
        include_archived: bool | None = False,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IdeaListEnvelope, ListIdeasErrorBody]:
        """Returns the workspace's idea cards, freshest first (pinned cards first). Each card includes the most recent
        entry preview, entry count, audio flag, and polish count. Requires a workspace-scoped API key or the
        ``X-Aidelly-Workspace-Id`` header.

        Args:
            include_archived: When ``true``, archived ideas are included in the response.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ideas"),
            query_params=[param[bool | None]("include_archived", include_archived)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[IdeaListEnvelope],
            error_mapper=list_ideas_error_mapper,
            request_options=request_options,
        )


class AsyncIdeasWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_idea(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: CreateIdeaRequest | CreateIdeaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IdeaEnvelope, CreateIdeaErrorBody]:
        """Creates a blank idea, or seeds one from a writing prompt or trending topic. When ``initial_body`` (or
        ``seed_topic``) is provided, that text is stored as the idea's first timeline entry so the editor opens with
        something to build on.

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
            url_template=self._server.default("/ideas"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[CreateIdeaRequest | CreateIdeaRequestDict | None](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[IdeaEnvelope],
            error_mapper=create_idea_error_mapper,
            request_options=request_options,
        )

    async def list_ideas(
        self,
        *,
        include_archived: bool | None = False,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IdeaListEnvelope, ListIdeasErrorBody]:
        """Returns the workspace's idea cards, freshest first (pinned cards first). Each card includes the most recent
        entry preview, entry count, audio flag, and polish count. Requires a workspace-scoped API key or the
        ``X-Aidelly-Workspace-Id`` header.

        Args:
            include_archived: When ``true``, archived ideas are included in the response.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ideas"),
            query_params=[param[bool | None]("include_archived", include_archived)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[IdeaListEnvelope],
            error_mapper=list_ideas_error_mapper,
            request_options=request_options,
        )
