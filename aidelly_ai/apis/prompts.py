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
from ..errors.list_prompts_error import ListPromptsErrorBody, list_prompts_error_mapper
from ..errors.run_prompt_error import RunPromptErrorBody, run_prompt_error_mapper
from ..models.prompts_run_request import PromptsRunRequest, PromptsRunRequestDict
from ..models.usage_envelope import UsageEnvelope
from ..server.server import Server


class Prompts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PromptsWithRawResponse(client, server, auth)

    def list_prompts(
        self, *, limit: int | None = 20, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> UsageEnvelope:
        """List reusable prompt templates available in the selected workspace. Returns templates to inspect and select
        before execution; use limit (1-50) and cursor for pagination. Does not run prompts.

        Args:
            limit: Value sent with the request.
            cursor: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(self._with_raw_response.list_prompts(limit=limit, cursor=cursor, request_options=request_options))

    def run_prompt(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PromptsRunRequest | PromptsRunRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Run a saved prompt template by id with its template variables in input_values. Generates an AI result, spends
        the applicable AI credits, and saves the prompt run. Template ids come from aidelly_list_prompts. Returns the
        generated result. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
        return unwrap(self._with_raw_response.run_prompt(id_, idempotency_key, body, request_options=request_options))

    @property
    def with_raw_response(self) -> PromptsWithRawResponse:
        return self._with_raw_response


class AsyncPrompts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPromptsWithRawResponse(client, server, auth)

    async def list_prompts(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """List reusable prompt templates available in the selected workspace. Returns templates to inspect and select
        before execution; use limit (1-50) and cursor for pagination. Does not run prompts.

        Args:
            limit: Value sent with the request.
            cursor: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Generic successful response envelope

        Raises:
            ApiError: Request validation failed (body, missing Idempotency-Key, or invalid Idempotency-Key) API key
                missing, invalid, or expired API key scope or context restriction failed API key exceeded allowed
                request throughput Unexpected server-side failure ``error`` is ``ErrorEnvelope | RawError``."""
        return unwrap(
            await self._with_raw_response.list_prompts(limit=limit, cursor=cursor, request_options=request_options)
        )

    async def run_prompt(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PromptsRunRequest | PromptsRunRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsageEnvelope:
        """Run a saved prompt template by id with its template variables in input_values. Generates an AI result, spends
        the applicable AI credits, and saves the prompt run. Template ids come from aidelly_list_prompts. Returns the
        generated result. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            await self._with_raw_response.run_prompt(id_, idempotency_key, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPromptsWithRawResponse:
        return self._with_raw_response


class PromptsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_prompts(
        self, *, limit: int | None = 20, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsageEnvelope, ListPromptsErrorBody]:
        """List reusable prompt templates available in the selected workspace. Returns templates to inspect and select
        before execution; use limit (1-50) and cursor for pagination. Does not run prompts.

        Args:
            limit: Value sent with the request.
            cursor: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prompts"),
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=list_prompts_error_mapper,
            request_options=request_options,
        )

    def run_prompt(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PromptsRunRequest | PromptsRunRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, RunPromptErrorBody]:
        """Run a saved prompt template by id with its template variables in input_values. Generates an AI result, spends
        the applicable AI credits, and saves the prompt run. Template ids come from aidelly_list_prompts. Returns the
        generated result. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/prompts/{id}/run"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[PromptsRunRequest | PromptsRunRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[UsageEnvelope],
            error_mapper=run_prompt_error_mapper,
            request_options=request_options,
        )


class AsyncPromptsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_prompts(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, ListPromptsErrorBody]:
        """List reusable prompt templates available in the selected workspace. Returns templates to inspect and select
        before execution; use limit (1-50) and cursor for pagination. Does not run prompts.

        Args:
            limit: Value sent with the request.
            cursor: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prompts"),
            query_params=[param[int | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=list_prompts_error_mapper,
            request_options=request_options,
        )

    async def run_prompt(
        self,
        id_: UUID,
        idempotency_key: str,
        body: PromptsRunRequest | PromptsRunRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsageEnvelope, RunPromptErrorBody]:
        """Run a saved prompt template by id with its template variables in input_values. Generates an AI result, spends
        the applicable AI credits, and saves the prompt run. Template ids come from aidelly_list_prompts. Returns the
        generated result. Retry-safe: a repeat call with the same idempotency_key returns the original result.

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
            url_template=self._server.default("/prompts/{id}/run"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=json_body[PromptsRunRequest | PromptsRunRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[UsageEnvelope],
            error_mapper=run_prompt_error_mapper,
            request_options=request_options,
        )
