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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_activity_error import ListActivityErrorBody, list_activity_error_mapper
from ..models.activity_list_envelope import ActivityListEnvelope
from ..models.enums.actor_type_list_activity import ActorTypeListActivityOrStr
from ..server.server import Server


class Activity:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ActivityWithRawResponse(client, server, auth)

    def list_activity(
        self,
        *,
        action: str | None = None,
        actor_type: ActorTypeListActivityOrStr | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActivityListEnvelope:
        """Returns workspace activity events with optional filtering. Uses cursor-based pagination; ``limit`` is 1–100
        (default 50).

        Filters:
        - ``action``: Exact match on activity action (e.g., "post_created", "member_added").
        - ``actor_type``: Filter by actor type (user, system, api, automation).
        - ``since``: ISO 8601 timestamp; returns events at or after this time.
        - ``until``: ISO 8601 timestamp; returns events at or before this time.
        - ``cursor``: Opaque pagination cursor (omit on first request).
        - ``limit``: Page size (1–100, default 50).

        Note: Response excludes ``before_state`` and ``after_state`` fields (PII/security risk). The audit trail is
        metadata-only; detailed state changes require a separate design.

        Args:
            action: Exact match on activity action (e.g., "post_created").
            actor_type: Filter by actor type.
            since: ISO 8601 timestamp; returns events at or after this time.
            until: ISO 8601 timestamp; returns events at or before this time.
            limit: Page size (1–100, default 50).
            cursor: Opaque cursor for next page (omit on first request).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Activity event list with cursor pagination

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_activity(
                action=action,
                actor_type=actor_type,
                since=since,
                until=until,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ActivityWithRawResponse:
        return self._with_raw_response


class AsyncActivity:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncActivityWithRawResponse(client, server, auth)

    async def list_activity(
        self,
        *,
        action: str | None = None,
        actor_type: ActorTypeListActivityOrStr | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActivityListEnvelope:
        """Returns workspace activity events with optional filtering. Uses cursor-based pagination; ``limit`` is 1–100
        (default 50).

        Filters:
        - ``action``: Exact match on activity action (e.g., "post_created", "member_added").
        - ``actor_type``: Filter by actor type (user, system, api, automation).
        - ``since``: ISO 8601 timestamp; returns events at or after this time.
        - ``until``: ISO 8601 timestamp; returns events at or before this time.
        - ``cursor``: Opaque pagination cursor (omit on first request).
        - ``limit``: Page size (1–100, default 50).

        Note: Response excludes ``before_state`` and ``after_state`` fields (PII/security risk). The audit trail is
        metadata-only; detailed state changes require a separate design.

        Args:
            action: Exact match on activity action (e.g., "post_created").
            actor_type: Filter by actor type.
            since: ISO 8601 timestamp; returns events at or after this time.
            until: ISO 8601 timestamp; returns events at or before this time.
            limit: Page size (1–100, default 50).
            cursor: Opaque cursor for next page (omit on first request).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Activity event list with cursor pagination

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_activity(
                action=action,
                actor_type=actor_type,
                since=since,
                until=until,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncActivityWithRawResponse:
        return self._with_raw_response


class ActivityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_activity(
        self,
        *,
        action: str | None = None,
        actor_type: ActorTypeListActivityOrStr | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActivityListEnvelope, ListActivityErrorBody]:
        """Returns workspace activity events with optional filtering. Uses cursor-based pagination; ``limit`` is 1–100
        (default 50).

        Filters:
        - ``action``: Exact match on activity action (e.g., "post_created", "member_added").
        - ``actor_type``: Filter by actor type (user, system, api, automation).
        - ``since``: ISO 8601 timestamp; returns events at or after this time.
        - ``until``: ISO 8601 timestamp; returns events at or before this time.
        - ``cursor``: Opaque pagination cursor (omit on first request).
        - ``limit``: Page size (1–100, default 50).

        Note: Response excludes ``before_state`` and ``after_state`` fields (PII/security risk). The audit trail is
        metadata-only; detailed state changes require a separate design.

        Args:
            action: Exact match on activity action (e.g., "post_created").
            actor_type: Filter by actor type.
            since: ISO 8601 timestamp; returns events at or after this time.
            until: ISO 8601 timestamp; returns events at or before this time.
            limit: Page size (1–100, default 50).
            cursor: Opaque cursor for next page (omit on first request).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/activity"),
            query_params=[
                param[str | None]("action", action),
                param[ActorTypeListActivityOrStr | None]("actor_type", actor_type),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ActivityListEnvelope],
            error_mapper=list_activity_error_mapper,
            request_options=request_options,
        )


class AsyncActivityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_activity(
        self,
        *,
        action: str | None = None,
        actor_type: ActorTypeListActivityOrStr | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActivityListEnvelope, ListActivityErrorBody]:
        """Returns workspace activity events with optional filtering. Uses cursor-based pagination; ``limit`` is 1–100
        (default 50).

        Filters:
        - ``action``: Exact match on activity action (e.g., "post_created", "member_added").
        - ``actor_type``: Filter by actor type (user, system, api, automation).
        - ``since``: ISO 8601 timestamp; returns events at or after this time.
        - ``until``: ISO 8601 timestamp; returns events at or before this time.
        - ``cursor``: Opaque pagination cursor (omit on first request).
        - ``limit``: Page size (1–100, default 50).

        Note: Response excludes ``before_state`` and ``after_state`` fields (PII/security risk). The audit trail is
        metadata-only; detailed state changes require a separate design.

        Args:
            action: Exact match on activity action (e.g., "post_created").
            actor_type: Filter by actor type.
            since: ISO 8601 timestamp; returns events at or after this time.
            until: ISO 8601 timestamp; returns events at or before this time.
            limit: Page size (1–100, default 50).
            cursor: Opaque cursor for next page (omit on first request).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/activity"),
            query_params=[
                param[str | None]("action", action),
                param[ActorTypeListActivityOrStr | None]("actor_type", actor_type),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ActivityListEnvelope],
            error_mapper=list_activity_error_mapper,
            request_options=request_options,
        )
