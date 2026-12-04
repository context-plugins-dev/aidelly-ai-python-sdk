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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_inbox_automation_error import CreateInboxAutomationErrorBody, create_inbox_automation_error_mapper
from ..errors.delete_inbox_automation_error import DeleteInboxAutomationErrorBody, delete_inbox_automation_error_mapper
from ..errors.draft_inbox_reply_error import DraftInboxReplyErrorBody, draft_inbox_reply_error_mapper
from ..errors.get_inbox_lead_error import GetInboxLeadErrorBody, get_inbox_lead_error_mapper
from ..errors.list_inbox_automations_error import ListInboxAutomationsErrorBody, list_inbox_automations_error_mapper
from ..errors.list_inbox_items_error import ListInboxItemsErrorBody, list_inbox_items_error_mapper
from ..errors.list_inbox_leads_error import ListInboxLeadsErrorBody, list_inbox_leads_error_mapper
from ..errors.respond_inbox_item_error import RespondInboxItemErrorBody, respond_inbox_item_error_mapper
from ..errors.update_inbox_automation_error import UpdateInboxAutomationErrorBody, update_inbox_automation_error_mapper
from ..models.enums.stage import StageOrStr
from ..models.inbox_automations_request import InboxAutomationsRequest, InboxAutomationsRequestDict
from ..models.inbox_automations_request_update_inbox_automation import (
    InboxAutomationsRequestUpdateInboxAutomation,
    InboxAutomationsRequestUpdateInboxAutomationDict,
)
from ..models.usage_envelope import UsageEnvelope
from ..server.server import Server


class Inbox:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InboxWithRawResponse(client, server, auth)

    def create_inbox_automation(
        self,
        idempotency_key: str,
        body: InboxAutomationsRequest | InboxAutomationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Requires a workspace-scoped API key (or the X-Aidelly-Workspace-Id header). ``platform`` is optional and is
        derived from the selected account; supplying one that disagrees with the account is rejected. The account must
        be an Instagram account or Facebook Page the workspace has connected and not hidden via its sub-account
        allowlist.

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
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_inbox_automation(idempotency_key, body, request_options=request_options)
        )

    def delete_inbox_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Delete an inbox automatic reply rule by id. Removes its configuration so the rule no longer handles future
        triggers; returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
            self._with_raw_response.delete_inbox_automation(id_, idempotency_key, request_options=request_options)
        )

    def draft_inbox_reply(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Generate an AI reply draft for an inbox item by id. Returns suggested reply text and attempts to save it on
        the item, replacing any earlier AI draft. Spends AI credits. Sends nothing; aidelly_reply_to_inbox_item sends a
        reply. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(self._with_raw_response.draft_inbox_reply(id_, idempotency_key, request_options=request_options))

    def get_inbox_lead(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """One lead by id (the agent conversation id, as returned by the list and by the ``inbox.lead.captured``
        webhook's ``data.lead_id``). Same fields and access rules as the list. A conversation in another workspace or
        without a captured lead returns 404. Never the transcript or summary.

        Args:
            id_: Lead id (the agent conversation id).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_inbox_lead(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    def list_inbox_automations(self, *, request_options: RequestOptionsOrDict | None = None) -> UsageEnvelope:
        """List configured social inbox automation rules for the selected workspace, including their trigger and
        response settings. Reading rules does not enable them or send messages.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.list_inbox_automations(request_options=request_options))

    def list_inbox_items(
        self, *, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List social inbox messages and comments available in the selected workspace. Returns inbox items for triage
        or selecting an item to reply to; follow next_cursor for additional pages. Does not send replies.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.list_inbox_items(cursor=cursor, request_options=request_options))

    def list_inbox_leads(
        self,
        *,
        stage: StageOrStr | None = None,
        since: RFC3339DateTime | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Leads the AI DM agent captured: one per agent conversation whose ``lead_captured_at`` is set (the first email
        or phone number the agent collected). Newest capture first. Each item carries ``id`` (the agent conversation
        id), ``profile_id``, ``platform``, ``platform_account_id``, ``participant`` (``id``, ``handle``), ``stage``,
        ``status``, ``status_reason``, ``collected`` (string fields such as ``email``, ``phone``, ``name`` and the agent
        profile's custom fields), ``captured_at``, ``last_inbound_at``, ``created_at`` and ``updated_at``. Never the
        conversation transcript or summary. Needs a workspace in scope (workspace-scoped key or
        ``X-Aidelly-Workspace-Id``) and an owner, admin or member role; the client role gets 403 because leads are
        personal data. Returns an empty page while the AI DM agent is not enabled.

        Args:
            stage: Only leads currently at this qualification stage.
            since: Only leads captured at or after this ISO-8601 date-time (with offset, e.g. ``2026-10-01T00:00:00Z``).
            limit: Page size, 1-100. Default 25.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_inbox_leads(
                stage=stage,
                since=since,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def respond_inbox_item(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Send a reply to the message, comment or review behind an inbox item, with the reply text in body.message.
        Sends through the connected account on Instagram (DMs and comments), Mastodon and Google Business Profile
        reviews; on other platforms the item is marked handled and nothing is sent (sent: false), and an empty message
        also sends nothing. Returns the sent status and the provider message id when available. Retry-safe: a repeat
        call with the same idempotency_key returns the original result.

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
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(self._with_raw_response.respond_inbox_item(id_, idempotency_key, request_options=request_options))

    def update_inbox_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: InboxAutomationsRequestUpdateInboxAutomation | InboxAutomationsRequestUpdateInboxAutomationDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Every field is optional; supply at least one. Changing ``platformAccountId`` requires a workspace-scoped API
        key (or the X-Aidelly-Workspace-Id header), moves the stored ``platform`` to the selected account's platform,
        and clears Instagram-only fields when the rule moves onto a Facebook Page.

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
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_inbox_automation(id_, idempotency_key, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> InboxWithRawResponse:
        return self._with_raw_response


class AsyncInbox:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInboxWithRawResponse(client, server, auth)

    async def create_inbox_automation(
        self,
        idempotency_key: str,
        body: InboxAutomationsRequest | InboxAutomationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Requires a workspace-scoped API key (or the X-Aidelly-Workspace-Id header). ``platform`` is optional and is
        derived from the selected account; supplying one that disagrees with the account is rejected. The account must
        be an Instagram account or Facebook Page the workspace has connected and not hidden via its sub-account
        allowlist.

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
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_inbox_automation(
                idempotency_key, body, request_options=request_options
            ),
        )

    async def delete_inbox_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Delete an inbox automatic reply rule by id. Removes its configuration so the rule no longer handles future
        triggers; returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
            await self._with_raw_response.delete_inbox_automation(id_, idempotency_key, request_options=request_options)
        )

    async def draft_inbox_reply(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Generate an AI reply draft for an inbox item by id. Returns suggested reply text and attempts to save it on
        the item, replacing any earlier AI draft. Spends AI credits. Sends nothing; aidelly_reply_to_inbox_item sends a
        reply. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.draft_inbox_reply(id_, idempotency_key, request_options=request_options)
        )

    async def get_inbox_lead(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """One lead by id (the agent conversation id, as returned by the list and by the ``inbox.lead.captured``
        webhook's ``data.lead_id``). Same fields and access rules as the list. A conversation in another workspace or
        without a captured lead returns 404. Never the transcript or summary.

        Args:
            id_: Lead id (the agent conversation id).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_inbox_lead(
                id_, x_aidelly_workspace_id=x_aidelly_workspace_id, request_options=request_options
            ),
        )

    async def list_inbox_automations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List configured social inbox automation rules for the selected workspace, including their trigger and
        response settings. Reading rules does not enable them or send messages.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.list_inbox_automations(request_options=request_options))

    async def list_inbox_items(
        self, *, cursor: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List social inbox messages and comments available in the selected workspace. Returns inbox items for triage
        or selecting an item to reply to; follow next_cursor for additional pages. Does not send replies.

        Args:
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page. When both ``cursor`` and offset-style parameters
                are sent, the cursor wins.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(await self._with_raw_response.list_inbox_items(cursor=cursor, request_options=request_options))

    async def list_inbox_leads(
        self,
        *,
        stage: StageOrStr | None = None,
        since: RFC3339DateTime | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Leads the AI DM agent captured: one per agent conversation whose ``lead_captured_at`` is set (the first email
        or phone number the agent collected). Newest capture first. Each item carries ``id`` (the agent conversation
        id), ``profile_id``, ``platform``, ``platform_account_id``, ``participant`` (``id``, ``handle``), ``stage``,
        ``status``, ``status_reason``, ``collected`` (string fields such as ``email``, ``phone``, ``name`` and the agent
        profile's custom fields), ``captured_at``, ``last_inbound_at``, ``created_at`` and ``updated_at``. Never the
        conversation transcript or summary. Needs a workspace in scope (workspace-scoped key or
        ``X-Aidelly-Workspace-Id``) and an owner, admin or member role; the client role gets 403 because leads are
        personal data. Returns an empty page while the AI DM agent is not enabled.

        Args:
            stage: Only leads currently at this qualification stage.
            since: Only leads captured at or after this ISO-8601 date-time (with offset, e.g. ``2026-10-01T00:00:00Z``).
            limit: Page size, 1-100. Default 25.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_inbox_leads(
                stage=stage,
                since=since,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def respond_inbox_item(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """Send a reply to the message, comment or review behind an inbox item, with the reply text in body.message.
        Sends through the connected account on Instagram (DMs and comments), Mastodon and Google Business Profile
        reviews; on other platforms the item is marked handled and nothing is sent (sent: false), and an empty message
        also sends nothing. Returns the sent status and the provider message id when available. Retry-safe: a repeat
        call with the same idempotency_key returns the original result.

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
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.respond_inbox_item(id_, idempotency_key, request_options=request_options)
        )

    async def update_inbox_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: InboxAutomationsRequestUpdateInboxAutomation | InboxAutomationsRequestUpdateInboxAutomationDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Every field is optional; supply at least one. Changing ``platformAccountId`` requires a workspace-scoped API
        key (or the X-Aidelly-Workspace-Id header), moves the stored ``platform`` to the selected account's platform,
        and clears Instagram-only fields when the rule moves onto a Facebook Page.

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
                missing, invalid, or expired API key scope or context restriction failed Resource not found API key
                exceeded allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_inbox_automation(
                id_, idempotency_key, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInboxWithRawResponse:
        return self._with_raw_response


class InboxWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_inbox_automation(
        self,
        idempotency_key: str,
        body: InboxAutomationsRequest | InboxAutomationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, CreateInboxAutomationErrorBody]:
        """Requires a workspace-scoped API key (or the X-Aidelly-Workspace-Id header). ``platform`` is optional and is
        derived from the selected account; supplying one that disagrees with the account is rejected. The account must
        be an Instagram account or Facebook Page the workspace has connected and not hidden via its sub-account
        allowlist.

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
            url_template=self._server.default("/inbox/automations"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[InboxAutomationsRequest | InboxAutomationsRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=create_inbox_automation_error_mapper,
            request_options=request_options,
        )

    def delete_inbox_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DeleteInboxAutomationErrorBody]:
        """Delete an inbox automatic reply rule by id. Removes its configuration so the rule no longer handles future
        triggers; returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
            url_template=self._server.default("/inbox/automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=delete_inbox_automation_error_mapper,
            request_options=request_options,
        )

    def draft_inbox_reply(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DraftInboxReplyErrorBody]:
        """Generate an AI reply draft for an inbox item by id. Returns suggested reply text and attempts to save it on
        the item, replacing any earlier AI draft. Spends AI credits. Sends nothing; aidelly_reply_to_inbox_item sends a
        reply. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            http_method="POST",
            url_template=self._server.default("/inbox/items/{id}/ai-draft"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=draft_inbox_reply_error_mapper,
            request_options=request_options,
        )

    def get_inbox_lead(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetInboxLeadErrorBody]:
        """One lead by id (the agent conversation id, as returned by the list and by the ``inbox.lead.captured``
        webhook's ``data.lead_id``). Same fields and access rules as the list. A conversation in another workspace or
        without a captured lead returns 404. Never the transcript or summary.

        Args:
            id_: Lead id (the agent conversation id).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/inbox/leads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=get_inbox_lead_error_mapper,
            request_options=request_options,
        )

    def list_inbox_automations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListInboxAutomationsErrorBody]:
        """List configured social inbox automation rules for the selected workspace, including their trigger and
        response settings. Reading rules does not enable them or send messages.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/inbox/automations"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_inbox_automations_error_mapper,
            request_options=request_options,
        )

    def list_inbox_items(
        self, *, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListInboxItemsErrorBody]:
        """List social inbox messages and comments available in the selected workspace. Returns inbox items for triage
        or selecting an item to reply to; follow next_cursor for additional pages. Does not send replies.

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
            url_template=self._server.default("/inbox/items"),
            query_params=[param[str | None]("cursor", cursor)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_inbox_items_error_mapper,
            request_options=request_options,
        )

    def list_inbox_leads(
        self,
        *,
        stage: StageOrStr | None = None,
        since: RFC3339DateTime | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListInboxLeadsErrorBody]:
        """Leads the AI DM agent captured: one per agent conversation whose ``lead_captured_at`` is set (the first email
        or phone number the agent collected). Newest capture first. Each item carries ``id`` (the agent conversation
        id), ``profile_id``, ``platform``, ``platform_account_id``, ``participant`` (``id``, ``handle``), ``stage``,
        ``status``, ``status_reason``, ``collected`` (string fields such as ``email``, ``phone``, ``name`` and the agent
        profile's custom fields), ``captured_at``, ``last_inbound_at``, ``created_at`` and ``updated_at``. Never the
        conversation transcript or summary. Needs a workspace in scope (workspace-scoped key or
        ``X-Aidelly-Workspace-Id``) and an owner, admin or member role; the client role gets 403 because leads are
        personal data. Returns an empty page while the AI DM agent is not enabled.

        Args:
            stage: Only leads currently at this qualification stage.
            since: Only leads captured at or after this ISO-8601 date-time (with offset, e.g. ``2026-10-01T00:00:00Z``).
            limit: Page size, 1-100. Default 25.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/inbox/leads"),
            query_params=[
                param[StageOrStr | None]("stage", stage),
                param[RFC3339DateTime | None]("since", since),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_inbox_leads_error_mapper,
            request_options=request_options,
        )

    def respond_inbox_item(
        self, id_: UUID, idempotency_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, RespondInboxItemErrorBody]:
        """Send a reply to the message, comment or review behind an inbox item, with the reply text in body.message.
        Sends through the connected account on Instagram (DMs and comments), Mastodon and Google Business Profile
        reviews; on other platforms the item is marked handled and nothing is sent (sent: false), and an empty message
        also sends nothing. Returns the sent status and the provider message id when available. Retry-safe: a repeat
        call with the same idempotency_key returns the original result.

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
            http_method="POST",
            url_template=self._server.default("/inbox/items/{id}/respond"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=respond_inbox_item_error_mapper,
            request_options=request_options,
        )

    def update_inbox_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: InboxAutomationsRequestUpdateInboxAutomation | InboxAutomationsRequestUpdateInboxAutomationDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateInboxAutomationErrorBody]:
        """Every field is optional; supply at least one. Changing ``platformAccountId`` requires a workspace-scoped API
        key (or the X-Aidelly-Workspace-Id header), moves the stored ``platform`` to the selected account's platform,
        and clears Instagram-only fields when the rule moves onto a Facebook Page.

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
            http_method="PATCH",
            url_template=self._server.default("/inbox/automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[
                InboxAutomationsRequestUpdateInboxAutomation | InboxAutomationsRequestUpdateInboxAutomationDict
            ](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=update_inbox_automation_error_mapper,
            request_options=request_options,
        )


class AsyncInboxWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_inbox_automation(
        self,
        idempotency_key: str,
        body: InboxAutomationsRequest | InboxAutomationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, CreateInboxAutomationErrorBody]:
        """Requires a workspace-scoped API key (or the X-Aidelly-Workspace-Id header). ``platform`` is optional and is
        derived from the selected account; supplying one that disagrees with the account is rejected. The account must
        be an Instagram account or Facebook Page the workspace has connected and not hidden via its sub-account
        allowlist.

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
            url_template=self._server.default("/inbox/automations"),
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[InboxAutomationsRequest | InboxAutomationsRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=create_inbox_automation_error_mapper,
            request_options=request_options,
        )

    async def delete_inbox_automation(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DeleteInboxAutomationErrorBody]:
        """Delete an inbox automatic reply rule by id. Removes its configuration so the rule no longer handles future
        triggers; returns the deletion result. Retry-safe: a repeat call with the same idempotency_key returns the
        original result.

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
            url_template=self._server.default("/inbox/automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=delete_inbox_automation_error_mapper,
            request_options=request_options,
        )

    async def draft_inbox_reply(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, DraftInboxReplyErrorBody]:
        """Generate an AI reply draft for an inbox item by id. Returns suggested reply text and attempts to save it on
        the item, replacing any earlier AI draft. Spends AI credits. Sends nothing; aidelly_reply_to_inbox_item sends a
        reply. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            http_method="POST",
            url_template=self._server.default("/inbox/items/{id}/ai-draft"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=draft_inbox_reply_error_mapper,
            request_options=request_options,
        )

    async def get_inbox_lead(
        self,
        id_: UUID,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, GetInboxLeadErrorBody]:
        """One lead by id (the agent conversation id, as returned by the list and by the ``inbox.lead.captured``
        webhook's ``data.lead_id``). Same fields and access rules as the list. A conversation in another workspace or
        without a captured lead returns 404. Never the transcript or summary.

        Args:
            id_: Lead id (the agent conversation id).
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/inbox/leads/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=get_inbox_lead_error_mapper,
            request_options=request_options,
        )

    async def list_inbox_automations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListInboxAutomationsErrorBody]:
        """List configured social inbox automation rules for the selected workspace, including their trigger and
        response settings. Reading rules does not enable them or send messages.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/inbox/automations"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_inbox_automations_error_mapper,
            request_options=request_options,
        )

    async def list_inbox_items(
        self, *, cursor: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListInboxItemsErrorBody]:
        """List social inbox messages and comments available in the selected workspace. Returns inbox items for triage
        or selecting an item to reply to; follow next_cursor for additional pages. Does not send replies.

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
            url_template=self._server.default("/inbox/items"),
            query_params=[param[str | None]("cursor", cursor)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_inbox_items_error_mapper,
            request_options=request_options,
        )

    async def list_inbox_leads(
        self,
        *,
        stage: StageOrStr | None = None,
        since: RFC3339DateTime | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListInboxLeadsErrorBody]:
        """Leads the AI DM agent captured: one per agent conversation whose ``lead_captured_at`` is set (the first email
        or phone number the agent collected). Newest capture first. Each item carries ``id`` (the agent conversation
        id), ``profile_id``, ``platform``, ``platform_account_id``, ``participant`` (``id``, ``handle``), ``stage``,
        ``status``, ``status_reason``, ``collected`` (string fields such as ``email``, ``phone``, ``name`` and the agent
        profile's custom fields), ``captured_at``, ``last_inbound_at``, ``created_at`` and ``updated_at``. Never the
        conversation transcript or summary. Needs a workspace in scope (workspace-scoped key or
        ``X-Aidelly-Workspace-Id``) and an owner, admin or member role; the client role gets 403 because leads are
        personal data. Returns an empty page while the AI DM agent is not enabled.

        Args:
            stage: Only leads currently at this qualification stage.
            since: Only leads captured at or after this ISO-8601 date-time (with offset, e.g. ``2026-10-01T00:00:00Z``).
            limit: Page size, 1-100. Default 25.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Treat it as opaque; its encoding is not
                part of the contract. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/inbox/leads"),
            query_params=[
                param[StageOrStr | None]("stage", stage),
                param[RFC3339DateTime | None]("since", since),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_inbox_leads_error_mapper,
            request_options=request_options,
        )

    async def respond_inbox_item(
        self, id_: UUID, idempotency_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, RespondInboxItemErrorBody]:
        """Send a reply to the message, comment or review behind an inbox item, with the reply text in body.message.
        Sends through the connected account on Instagram (DMs and comments), Mastodon and Google Business Profile
        reviews; on other platforms the item is marked handled and nothing is sent (sent: false), and an empty message
        also sends nothing. Returns the sent status and the provider message id when available. Retry-safe: a repeat
        call with the same idempotency_key returns the original result.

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
            http_method="POST",
            url_template=self._server.default("/inbox/items/{id}/respond"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=respond_inbox_item_error_mapper,
            request_options=request_options,
        )

    async def update_inbox_automation(
        self,
        id_: UUID,
        idempotency_key: str,
        body: InboxAutomationsRequestUpdateInboxAutomation | InboxAutomationsRequestUpdateInboxAutomationDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, UpdateInboxAutomationErrorBody]:
        """Every field is optional; supply at least one. Changing ``platformAccountId`` requires a workspace-scoped API
        key (or the X-Aidelly-Workspace-Id header), moves the stored ``platform`` to the selected account's platform,
        and clears Instagram-only fields when the rule moves onto a Facebook Page.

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
            http_method="PATCH",
            url_template=self._server.default("/inbox/automations/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[
                InboxAutomationsRequestUpdateInboxAutomation | InboxAutomationsRequestUpdateInboxAutomationDict
            ](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=update_inbox_automation_error_mapper,
            request_options=request_options,
        )
