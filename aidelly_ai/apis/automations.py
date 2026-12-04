from __future__ import annotations

from typing import Any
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
from ..errors.create_content_automation_error import (
    CreateContentAutomationErrorBody,
    create_content_automation_error_mapper,
)
from ..errors.delete_content_automation_error import (
    DeleteContentAutomationErrorBody,
    delete_content_automation_error_mapper,
)
from ..errors.get_content_automation_error import GetContentAutomationErrorBody, get_content_automation_error_mapper
from ..errors.list_content_automations_error import (
    ListContentAutomationsErrorBody,
    list_content_automations_error_mapper,
)
from ..errors.trigger_content_automation_error import (
    TriggerContentAutomationErrorBody,
    trigger_content_automation_error_mapper,
)
from ..errors.update_content_automation_error import (
    UpdateContentAutomationErrorBody,
    update_content_automation_error_mapper,
)
from ..models.usage_envelope import UsageEnvelope
from ..server.server import Server


class Automations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutomationsWithRawResponse(client, server, auth)

    def create_content_automation(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Create a content automation rule from the configuration in body. Supports scheduled content generation and
        YouTube repurposing rules. Active rules generate content and can schedule or publish it according to their
        approval settings; returns the saved rule. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_content_automation(idempotency_key, body, request_options=request_options)
        )

    def delete_content_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Delete a content automation rule by id. Removes the saved rule so it no longer runs on future triggers;
        returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.delete_content_automation(id_, idempotency_key, request_options=request_options)
        )

    def get_content_automation(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Read one saved content automation rule by id, including its configuration. Read-only. It does not run the
        automation.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.get_content_automation(id_, request_options=request_options))

    def list_content_automations(
        self, *, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List saved content automation rules for the selected workspace. Returns rule configuration and activity
        state; follow next_cursor for additional pages. Does not run or change rules.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.list_content_automations(cursor=cursor, request_options=request_options))

    def trigger_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Run a saved content automation rule by id on demand. Starts content generation with the rule's configuration,
        and the results can be scheduled or published according to its approval settings. Returns the trigger result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.trigger_content_automation(
                id_, idempotency_key, body, request_options=request_options
            ),
        )

    def update_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Update the saved content automation rule identified by id using the configuration in body. Overwrites the
        settings that control future generation, destinations, and approval behavior; active rules can schedule or
        publish content according to those settings. Returns the updated rule. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.update_content_automation(
                id_, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AutomationsWithRawResponse:
        return self._with_raw_response


class AsyncAutomations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutomationsWithRawResponse(client, server, auth)

    async def create_content_automation(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Create a content automation rule from the configuration in body. Supports scheduled content generation and
        YouTube repurposing rules. Active rules generate content and can schedule or publish it according to their
        approval settings; returns the saved rule. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_content_automation(
                idempotency_key, body, request_options=request_options
            ),
        )

    async def delete_content_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Delete a content automation rule by id. Removes the saved rule so it no longer runs on future triggers;
        returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_content_automation(
                id_, idempotency_key, request_options=request_options
            ),
        )

    async def get_content_automation(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Read one saved content automation rule by id, including its configuration. Read-only. It does not run the
        automation.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.get_content_automation(id_, request_options=request_options))

    async def list_content_automations(
        self, *, cursor: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List saved content automation rules for the selected workspace. Returns rule configuration and activity
        state; follow next_cursor for additional pages. Does not run or change rules.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_content_automations(cursor=cursor, request_options=request_options)
        )

    async def trigger_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Run a saved content automation rule by id on demand. Starts content generation with the rule's configuration,
        and the results can be scheduled or published according to its approval settings. Returns the trigger result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.trigger_content_automation(
                id_, idempotency_key, body, request_options=request_options
            ),
        )

    async def update_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Update the saved content automation rule identified by id using the configuration in body. Overwrites the
        settings that control future generation, destinations, and approval behavior; active rules can schedule or
        publish content according to those settings. Returns the updated rule. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found Idempotency
                conflict or state conflict API key exceeded allowed request throughput Unexpected server-side failure
                ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.update_content_automation(
                id_, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAutomationsWithRawResponse:
        return self._with_raw_response


class AutomationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_content_automation(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, CreateContentAutomationErrorBody]:
        """Create a content automation rule from the configuration in body. Supports scheduled content generation and
        YouTube repurposing rules. Active rules generate content and can schedule or publish it according to their
        approval settings; returns the saved rule. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/content-automations"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=create_content_automation_error_mapper,
            request_options=request_options,
        )

    def delete_content_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DeleteContentAutomationErrorBody]:
        """Delete a content automation rule by id. Removes the saved rule so it no longer runs on future triggers;
        returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/content-automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=delete_content_automation_error_mapper,
            request_options=request_options,
        )

    def get_content_automation(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, GetContentAutomationErrorBody]:
        """Read one saved content automation rule by id, including its configuration. Read-only. It does not run the
        automation.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/content-automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=get_content_automation_error_mapper,
            request_options=request_options,
        )

    def list_content_automations(
        self, *, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListContentAutomationsErrorBody]:
        """List saved content automation rules for the selected workspace. Returns rule configuration and activity
        state; follow next_cursor for additional pages. Does not run or change rules.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/content-automations"),
            query_params=[param[str | None]("cursor", cursor)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_content_automations_error_mapper,
            request_options=request_options,
        )

    def trigger_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, TriggerContentAutomationErrorBody]:
        """Run a saved content automation rule by id on demand. Starts content generation with the rule's configuration,
        and the results can be scheduled or published according to its approval settings. Returns the trigger result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/content-automations/{id}/trigger"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=trigger_content_automation_error_mapper,
            request_options=request_options,
        )

    def update_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateContentAutomationErrorBody]:
        """Update the saved content automation rule identified by id using the configuration in body. Overwrites the
        settings that control future generation, destinations, and approval behavior; active rules can schedule or
        publish content according to those settings. Returns the updated rule. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/content-automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=update_content_automation_error_mapper,
            request_options=request_options,
        )


class AsyncAutomationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_content_automation(
        self, idempotency_key: str, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, CreateContentAutomationErrorBody]:
        """Create a content automation rule from the configuration in body. Supports scheduled content generation and
        YouTube repurposing rules. Active rules generate content and can schedule or publish it according to their
        approval settings; returns the saved rule. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/content-automations"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=create_content_automation_error_mapper,
            request_options=request_options,
        )

    async def delete_content_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DeleteContentAutomationErrorBody]:
        """Delete a content automation rule by id. Removes the saved rule so it no longer runs on future triggers;
        returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the original
        result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/content-automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=delete_content_automation_error_mapper,
            request_options=request_options,
        )

    async def get_content_automation(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, GetContentAutomationErrorBody]:
        """Read one saved content automation rule by id, including its configuration. Read-only. It does not run the
        automation.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/content-automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=get_content_automation_error_mapper,
            request_options=request_options,
        )

    async def list_content_automations(
        self, *, cursor: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListContentAutomationsErrorBody]:
        """List saved content automation rules for the selected workspace. Returns rule configuration and activity
        state; follow next_cursor for additional pages. Does not run or change rules.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/content-automations"),
            query_params=[param[str | None]("cursor", cursor)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_content_automations_error_mapper,
            request_options=request_options,
        )

    async def trigger_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, TriggerContentAutomationErrorBody]:
        """Run a saved content automation rule by id on demand. Starts content generation with the rule's configuration,
        and the results can be scheduled or published according to its approval settings. Returns the trigger result.
        Retry-safe: a repeat call with the same idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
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
            url_template=self._server.default("/content-automations/{id}/trigger"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=trigger_content_automation_error_mapper,
            request_options=request_options,
        )

    async def update_content_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateContentAutomationErrorBody]:
        """Update the saved content automation rule identified by id using the configuration in body. Overwrites the
        settings that control future generation, destinations, and approval behavior; active rules can schedule or
        publish content according to those settings. Returns the updated rule. Retry-safe: a repeat call with the same
        idempotency_key returns the original result.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: Content automation rule. ``trigger_type`` defaults to ``schedule``. Set it to ``youtube_repurpose`` to
                create a standing repurposing rule (#1891): put the whole definition in ``source_config`` as ``{ source:
                { platform: "youtube", connectionId, channelId }, destinations: [{ platform, accountId }], skipHashtags:
                [], autoPublish: bool, aiOptimize: bool, includeImages: bool }``. ``platforms``,
                ``platform_account_ids``, ``auto_approve`` and ``include_media`` are then derived from ``source_config``
                and any values sent for them are ignored.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/content-automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[dict[str, Any]](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=update_content_automation_error_mapper,
            request_options=request_options,
        )
