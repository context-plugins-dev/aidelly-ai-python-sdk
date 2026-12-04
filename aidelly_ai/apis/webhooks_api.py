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
from ..errors.create_webhook_error import CreateWebhookErrorBody, create_webhook_error_mapper
from ..errors.delete_webhook_error import DeleteWebhookErrorBody, delete_webhook_error_mapper
from ..errors.list_webhook_deliveries_error import ListWebhookDeliveriesErrorBody, list_webhook_deliveries_error_mapper
from ..errors.list_webhooks_error import ListWebhooksErrorBody, list_webhooks_error_mapper
from ..models.create_webhook_request import CreateWebhookRequest, CreateWebhookRequestDict
from ..models.enums.status_aidelly_public_webhooks_api import StatusAidellyPublicWebhooksApiOrStr
from ..models.usage_envelope import UsageEnvelope
from ..models.webhook_envelope import WebhookEnvelope
from ..models.webhooks_deliveries_response import WebhooksDeliveriesResponse
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server, auth)

    def create_webhook(
        self,
        idempotency_key: str,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEnvelope:
        """The response returns ``webhook.secret`` (generated unless you send ``secret``). Each delivery is a POST with
        headers ``x-aidelly-event``, ``x-aidelly-event-id``, ``x-aidelly-timestamp`` (ISO-8601, new per attempt), and
        ``x-aidelly-signature: sha256=``, an HMAC-SHA256 keyed with the secret over ``${timestamp}.${rawBody}``. Verify
        against the raw body with a constant-time compare. No time window is enforced server-side; reject timestamps
        older than 5 minutes. Non-2xx responses are retried. Events: ``post.created``, ``post.scheduled``,
        ``post.published``, ``post.failed``, ``post.canceled``, ``inbox.item.created``, and ``inbox.lead.captured``.
        ``inbox.lead.captured`` fires once per AI DM agent conversation, when the agent first collects an email or phone
        number; its ``data`` is ``lead_id`` (the conversation id, readable with GET /inbox/leads/{id}), ``profile_id``,
        ``platform``, ``participant_id``, ``participant_handle``, ``stage``, ``collected`` (string fields) and
        ``captured_at``. It never carries the conversation transcript, and its event id is stable per lead, so dedupe on
        ``x-aidelly-event-id``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.create_webhook(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def delete_webhook(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Delete a webhook subscription by ID.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook deleted

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found Idempotency conflict or state conflict API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.delete_webhook(
                id_,
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        status: StatusAidellyPublicWebhooksApiOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhooksDeliveriesResponse:
        """Delivery history for one webhook subscription, newest first.

        ``status`` values:

        - ``pending`` — queued, not yet attempted
        - ``delivered`` — a 2xx was received
        - ``failed`` — will be retried; ``next_attempt_at`` is when
        - ``dead_letter`` — retries exhausted, or the webhook was disabled or
        deleted. These are never retried again.

        Cursor-paginated — see docs/public-api/pagination.md.

        Args:
            id_: Value sent with the request.
            status: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Delivery list

        Raises:
            ApiError: Resource not found API key exceeded allowed request throughput ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_webhook_deliveries(
                id_,
                status=status,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    def list_webhooks(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """List webhook subscriptions for post lifecycle and inbox events.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook subscriptions listed

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            self._with_raw_response.list_webhooks(
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server, auth)

    async def create_webhook(
        self,
        idempotency_key: str,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEnvelope:
        """The response returns ``webhook.secret`` (generated unless you send ``secret``). Each delivery is a POST with
        headers ``x-aidelly-event``, ``x-aidelly-event-id``, ``x-aidelly-timestamp`` (ISO-8601, new per attempt), and
        ``x-aidelly-signature: sha256=``, an HMAC-SHA256 keyed with the secret over ``${timestamp}.${rawBody}``. Verify
        against the raw body with a constant-time compare. No time window is enforced server-side; reject timestamps
        older than 5 minutes. Non-2xx responses are retried. Events: ``post.created``, ``post.scheduled``,
        ``post.published``, ``post.failed``, ``post.canceled``, ``inbox.item.created``, and ``inbox.lead.captured``.
        ``inbox.lead.captured`` fires once per AI DM agent conversation, when the agent first collects an email or phone
        number; its ``data`` is ``lead_id`` (the conversation id, readable with GET /inbox/leads/{id}), ``profile_id``,
        ``platform``, ``participant_id``, ``participant_handle``, ``stage``, ``collected`` (string fields) and
        ``captured_at``. It never carries the conversation transcript, and its event id is stable per lead, so dedupe on
        ``x-aidelly-event-id``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook created

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed Idempotency conflict or state
                conflict API key exceeded allowed request throughput Unexpected server-side failure ``error`` is
                ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.create_webhook(
                idempotency_key,
                body,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def delete_webhook(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Delete a webhook subscription by ID.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook deleted

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed Resource not
                found Idempotency conflict or state conflict API key exceeded allowed request throughput Unexpected
                server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_webhook(
                id_,
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    async def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        status: StatusAidellyPublicWebhooksApiOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhooksDeliveriesResponse:
        """Delivery history for one webhook subscription, newest first.

        ``status`` values:

        - ``pending`` — queued, not yet attempted
        - ``delivered`` — a 2xx was received
        - ``failed`` — will be retried; ``next_attempt_at`` is when
        - ``dead_letter`` — retries exhausted, or the webhook was disabled or
        deleted. These are never retried again.

        Cursor-paginated — see docs/public-api/pagination.md.

        Args:
            id_: Value sent with the request.
            status: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Delivery list

        Raises:
            ApiError: Resource not found API key exceeded allowed request throughput ``error`` is ``ErrorEnvelope |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_webhook_deliveries(
                id_,
                status=status,
                limit=limit,
                cursor=cursor,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                request_options=request_options,
            ),
        )

    async def list_webhooks(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """List webhook subscriptions for post lifecycle and inbox events.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook subscriptions listed

        Raises:
            ApiError: API key missing, invalid, or expired API key scope or context restriction failed API key exceeded
                allowed request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_webhooks(
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                x_aidelly_brand_id=x_aidelly_brand_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_webhook(
        self,
        idempotency_key: str,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEnvelope, CreateWebhookErrorBody]:
        """The response returns ``webhook.secret`` (generated unless you send ``secret``). Each delivery is a POST with
        headers ``x-aidelly-event``, ``x-aidelly-event-id``, ``x-aidelly-timestamp`` (ISO-8601, new per attempt), and
        ``x-aidelly-signature: sha256=``, an HMAC-SHA256 keyed with the secret over ``${timestamp}.${rawBody}``. Verify
        against the raw body with a constant-time compare. No time window is enforced server-side; reject timestamps
        older than 5 minutes. Non-2xx responses are retried. Events: ``post.created``, ``post.scheduled``,
        ``post.published``, ``post.failed``, ``post.canceled``, ``inbox.item.created``, and ``inbox.lead.captured``.
        ``inbox.lead.captured`` fires once per AI DM agent conversation, when the agent first collects an email or phone
        number; its ``data`` is ``lead_id`` (the conversation id, readable with GET /inbox/leads/{id}), ``profile_id``,
        ``platform``, ``participant_id``, ``participant_handle``, ``stage``, ``collected`` (string fields) and
        ``captured_at``. It never carries the conversation transcript, and its event id is stable per lead, so dedupe on
        ``x-aidelly-event-id``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhooks"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[CreateWebhookRequest | CreateWebhookRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WebhookEnvelope],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    def delete_webhook(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, DeleteWebhookErrorBody]:
        """Delete a webhook subscription by ID.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        status: StatusAidellyPublicWebhooksApiOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhooksDeliveriesResponse, ListWebhookDeliveriesErrorBody]:
        """Delivery history for one webhook subscription, newest first.

        ``status`` values:

        - ``pending`` — queued, not yet attempted
        - ``delivered`` — a 2xx was received
        - ``failed`` — will be retried; ``next_attempt_at`` is when
        - ``dead_letter`` — retries exhausted, or the webhook was disabled or
        deleted. These are never retried again.

        Cursor-paginated — see docs/public-api/pagination.md.

        Args:
            id_: Value sent with the request.
            status: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks/{id}/deliveries"),
            path_params=[param[UUID]("id", id_)],
            query_params=[
                param[StatusAidellyPublicWebhooksApiOrStr | None]("status", status),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WebhooksDeliveriesResponse],
            error_mapper=list_webhook_deliveries_error_mapper,
            request_options=request_options,
        )

    def list_webhooks(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListWebhooksErrorBody]:
        """List webhook subscriptions for post lifecycle and inbox events.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks"),
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_webhook(
        self,
        idempotency_key: str,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEnvelope, CreateWebhookErrorBody]:
        """The response returns ``webhook.secret`` (generated unless you send ``secret``). Each delivery is a POST with
        headers ``x-aidelly-event``, ``x-aidelly-event-id``, ``x-aidelly-timestamp`` (ISO-8601, new per attempt), and
        ``x-aidelly-signature: sha256=``, an HMAC-SHA256 keyed with the secret over ``${timestamp}.${rawBody}``. Verify
        against the raw body with a constant-time compare. No time window is enforced server-side; reject timestamps
        older than 5 minutes. Non-2xx responses are retried. Events: ``post.created``, ``post.scheduled``,
        ``post.published``, ``post.failed``, ``post.canceled``, ``inbox.item.created``, and ``inbox.lead.captured``.
        ``inbox.lead.captured`` fires once per AI DM agent conversation, when the agent first collects an email or phone
        number; its ``data`` is ``lead_id`` (the conversation id, readable with GET /inbox/leads/{id}), ``profile_id``,
        ``platform``, ``participant_id``, ``participant_handle``, ``stage``, ``collected`` (string fields) and
        ``captured_at``. It never carries the conversation transcript, and its event id is stable per lead, so dedupe on
        ``x-aidelly-event-id``.

        Args:
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            body: The request body.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhooks"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            body=json_body[CreateWebhookRequest | CreateWebhookRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WebhookEnvelope],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    async def delete_webhook(
        self,
        id_: UUID,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, DeleteWebhookErrorBody]:
        """Delete a webhook subscription by ID.

        Args:
            id_: Value sent with the request.
            idempotency_key: Required on all write endpoints. 1-255 printable ASCII characters (0x21-0x7E): letters,
                digits, and punctuation such as ``-``, ``_``, ``.``, and ``:`` are allowed; spaces, control characters,
                and non-ASCII are not. Leading and trailing whitespace is trimmed. An invalid key returns 400
                ``PUBLIC_API_IDEMPOTENCY_KEY_INVALID``; a missing key returns 400 ``PUBLIC_API_IDEMPOTENCY_REQUIRED``.
                Keys are scoped to the API key, method, and path.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    async def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        status: StatusAidellyPublicWebhooksApiOrStr | None = None,
        limit: int | None = 25,
        cursor: str | None = None,
        x_aidelly_workspace_id: UUID | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhooksDeliveriesResponse, ListWebhookDeliveriesErrorBody]:
        """Delivery history for one webhook subscription, newest first.

        ``status`` values:

        - ``pending`` — queued, not yet attempted
        - ``delivered`` — a 2xx was received
        - ``failed`` — will be retried; ``next_attempt_at`` is when
        - ``dead_letter`` — retries exhausted, or the webhook was disabled or
        deleted. These are never retried again.

        Cursor-paginated — see docs/public-api/pagination.md.

        Args:
            id_: Value sent with the request.
            status: Value sent with the request.
            limit: Page size. Use ``cursor`` to page beyond this many results.
            cursor: Opaque cursor from a previous response's ``next_cursor``. Omit to start at the first page.
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks/{id}/deliveries"),
            path_params=[param[UUID]("id", id_)],
            query_params=[
                param[StatusAidellyPublicWebhooksApiOrStr | None]("status", status),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WebhooksDeliveriesResponse],
            error_mapper=list_webhook_deliveries_error_mapper,
            request_options=request_options,
        )

    async def list_webhooks(
        self,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        x_aidelly_brand_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListWebhooksErrorBody]:
        """List webhook subscriptions for post lifecycle and inbox events.

        Args:
            x_aidelly_workspace_id: Optional workspace scope override for workspace-compatible API keys.
            x_aidelly_brand_id: Optional brand scope override for brand-compatible API keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks"),
            headers=[
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
                param[str | None]("x-aidelly-brand-id", x_aidelly_brand_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )
