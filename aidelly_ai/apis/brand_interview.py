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
from ..models.ideas_interview_questions_request import (
    IdeasInterviewQuestionsRequest,
    IdeasInterviewQuestionsRequestDict,
)
from ..models.ideas_interview_questions_response import IdeasInterviewQuestionsResponse
from ..server.server import Server


class BrandInterview:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BrandInterviewWithRawResponse(client, server, auth)

    def generate_brand_interview_questions(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: IdeasInterviewQuestionsRequest | IdeasInterviewQuestionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IdeasInterviewQuestionsResponse:
        """Public API preview. Returns a brand-aware list of interview questions for the current workspace. Default
        count is 8. The client walks the user through them one at a time and POSTs each answer to /ideas as a new idea
        with ``origin = brand_interview``.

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
            Generated question track

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.generate_brand_interview_questions(
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> BrandInterviewWithRawResponse:
        return self._with_raw_response


class AsyncBrandInterview:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBrandInterviewWithRawResponse(client, server, auth)

    async def generate_brand_interview_questions(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: IdeasInterviewQuestionsRequest | IdeasInterviewQuestionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IdeasInterviewQuestionsResponse:
        """Public API preview. Returns a brand-aware list of interview questions for the current workspace. Default
        count is 8. The client walks the user through them one at a time and POSTs each answer to /ideas as a new idea
        with ``origin = brand_interview``.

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
            Generated question track

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.generate_brand_interview_questions(
                idempotency_key,
                x_aidelly_workspace_id=x_aidelly_workspace_id,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBrandInterviewWithRawResponse:
        return self._with_raw_response


class BrandInterviewWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def generate_brand_interview_questions(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: IdeasInterviewQuestionsRequest | IdeasInterviewQuestionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IdeasInterviewQuestionsResponse, RawError]:
        """Public API preview. Returns a brand-aware list of interview questions for the current workspace. Default
        count is 8. The client walks the user through them one at a time and POSTs each answer to /ideas as a new idea
        with ``origin = brand_interview``.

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
            url_template=self._server.default("/ideas/interview/questions"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[IdeasInterviewQuestionsRequest | IdeasInterviewQuestionsRequestDict | None](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[IdeasInterviewQuestionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncBrandInterviewWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def generate_brand_interview_questions(
        self,
        idempotency_key: str,
        *,
        x_aidelly_workspace_id: UUID | None = None,
        body: IdeasInterviewQuestionsRequest | IdeasInterviewQuestionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IdeasInterviewQuestionsResponse, RawError]:
        """Public API preview. Returns a brand-aware list of interview questions for the current workspace. Default
        count is 8. The client walks the user through them one at a time and POSTs each answer to /ideas as a new idea
        with ``origin = brand_interview``.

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
            url_template=self._server.default("/ideas/interview/questions"),
            headers=[
                param[str]("Idempotency-Key", idempotency_key),
                param[UUID | None]("x-aidelly-workspace-id", x_aidelly_workspace_id),
            ],
            body=json_body[IdeasInterviewQuestionsRequest | IdeasInterviewQuestionsRequestDict | None](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[IdeasInterviewQuestionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
