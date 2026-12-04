from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import AsyncAccounts
from .apis.activity import AsyncActivity
from .apis.analytics import AsyncAnalytics
from .apis.approval_settings import AsyncApprovalSettings
from .apis.approvals import AsyncApprovals
from .apis.automations import AsyncAutomations
from .apis.bio import AsyncBio
from .apis.brand import AsyncBrand
from .apis.brand_interview import AsyncBrandInterview
from .apis.calendar import AsyncCalendar
from .apis.campaigns import AsyncCampaigns
from .apis.client_review_links import AsyncClientReviewLinks
from .apis.competitors import AsyncCompetitors
from .apis.connect_links import AsyncConnectLinks
from .apis.connections import AsyncConnections
from .apis.creators import AsyncCreators
from .apis.destination_presets import AsyncDestinationPresets
from .apis.drafts import AsyncDrafts
from .apis.ecommerce import AsyncEcommerce
from .apis.ideas import AsyncIdeas
from .apis.image_editor import AsyncImageEditor
from .apis.inbox import AsyncInbox
from .apis.links import AsyncLinks
from .apis.media import AsyncMedia
from .apis.photos import AsyncPhotos
from .apis.post_approvals import AsyncPostApprovals
from .apis.posts import AsyncPosts
from .apis.prompts import AsyncPrompts
from .apis.queues import AsyncQueues
from .apis.report_links import AsyncReportLinks
from .apis.reports import AsyncReports
from .apis.repurpose import AsyncRepurpose
from .apis.scheduled_posts import AsyncScheduledPosts
from .apis.tasks import AsyncTasks
from .apis.usage import AsyncUsage
from .apis.viral_trends import AsyncViralTrends
from .apis.webhooks_api import AsyncWebhooksApi
from .apis.white_label import AsyncWhiteLabel
from .apis.workspaces import AsyncWorkspaces
from .auth import AsyncAuthSchemes, Oauth2Scope
from .base_client import DEFAULT_TIMEOUT, BaseAidellyAiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncAuthorizationCodeCredentials,
    AsyncAuthorizationCodeCredentialsOrDict,
    AsyncAuthorizationCodeTokenSource,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncOAuth2RefreshableScheme,
    AsyncRawClient,
    AsyncRefreshableTokenSource,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    client_secret_basic,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAidellyAiClient(BaseAidellyAiClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
        oauth2: AsyncAuthorizationCodeCredentialsOrDict[Oauth2Scope] | None = None,
        oauth2_token_source: AsyncRefreshableTokenSource[AsyncAuthorizationCodeCredentials[Oauth2Scope]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AidellyAiClient/1.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if bearer_auth is None:
            bearer_auth = os.environ.get("AIDELLY_AI_BEARER_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            oauth2=(
                AsyncOAuth2RefreshableScheme(
                    credentials=AsyncAuthorizationCodeCredentials[Oauth2Scope].coerce(
                        oauth2,
                        default_scopes=[
                            "posts:write",
                            "posts:read",
                            "photos:write",
                            "media:write",
                            "connections:read",
                            "webhooks:manage",
                            "approvals:read",
                            "approvals:write",
                            "inbox:read",
                            "inbox:write",
                            "automations:read",
                            "automations:write",
                            "queues:read",
                            "queues:write",
                            "destination-presets:read",
                            "destination-presets:write",
                            "calendar:read",
                            "calendar:write",
                            "analytics:read",
                            "analytics:write",
                            "brand:read",
                            "brand:write",
                            "workspaces:read",
                            "workspaces:write",
                            "team:read",
                            "team:write",
                            "repurpose:read",
                            "repurpose:write",
                            "ideas:read",
                            "ideas:write",
                            "links:read",
                            "links:write",
                            "connect_links:read",
                            "connect_links:write",
                            "bio:read",
                            "bio:write",
                            "image_editor:read",
                            "image_editor:write",
                            "viral_trends:read",
                            "creators:read",
                            "creators:write",
                            "competitors:read",
                            "competitors:write",
                            "reports:read",
                            "reports:write",
                            "tasks:read",
                            "tasks:write",
                            "white-label:read",
                            "white-label:write",
                            "drafts:read",
                            "drafts:write",
                            "activity:read",
                            "credits:read",
                            "comments:read",
                            "comments:write",
                            "prompts:read",
                            "prompts:write",
                        ],
                    ),
                    source=(
                        oauth2_token_source
                        if oauth2_token_source is not None
                        else AsyncAuthorizationCodeTokenSource[Oauth2Scope](
                            client=self._raw_client,
                            authorization_url=self._server.auth_server("/authorize"),
                            token_url=self._server.auth_server("/token"),
                            refresh_url=self._server.auth_server("/token"),
                            placement=client_secret_basic,
                        )
                    ),
                )
                if oauth2 is not None
                else UnconfiguredAuthScheme("oauth2")
            ),
        )

    @cached_property
    def accounts(self) -> AsyncAccounts:
        return AsyncAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def activity(self) -> AsyncActivity:
        return AsyncActivity(self._raw_client, self._server, self._auth)

    @cached_property
    def analytics(self) -> AsyncAnalytics:
        return AsyncAnalytics(self._raw_client, self._server, self._auth)

    @cached_property
    def approval_settings(self) -> AsyncApprovalSettings:
        return AsyncApprovalSettings(self._raw_client, self._server, self._auth)

    @cached_property
    def approvals(self) -> AsyncApprovals:
        return AsyncApprovals(self._raw_client, self._server, self._auth)

    @cached_property
    def automations(self) -> AsyncAutomations:
        return AsyncAutomations(self._raw_client, self._server, self._auth)

    @cached_property
    def bio(self) -> AsyncBio:
        return AsyncBio(self._raw_client, self._server, self._auth)

    @cached_property
    def brand(self) -> AsyncBrand:
        return AsyncBrand(self._raw_client, self._server, self._auth)

    @cached_property
    def brand_interview(self) -> AsyncBrandInterview:
        return AsyncBrandInterview(self._raw_client, self._server, self._auth)

    @cached_property
    def calendar(self) -> AsyncCalendar:
        return AsyncCalendar(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> AsyncCampaigns:
        return AsyncCampaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def client_review_links(self) -> AsyncClientReviewLinks:
        return AsyncClientReviewLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def competitors(self) -> AsyncCompetitors:
        return AsyncCompetitors(self._raw_client, self._server, self._auth)

    @cached_property
    def connect_links(self) -> AsyncConnectLinks:
        return AsyncConnectLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> AsyncConnections:
        return AsyncConnections(self._raw_client, self._server, self._auth)

    @cached_property
    def creators(self) -> AsyncCreators:
        return AsyncCreators(self._raw_client, self._server, self._auth)

    @cached_property
    def destination_presets(self) -> AsyncDestinationPresets:
        return AsyncDestinationPresets(self._raw_client, self._server, self._auth)

    @cached_property
    def drafts(self) -> AsyncDrafts:
        return AsyncDrafts(self._raw_client, self._server, self._auth)

    @cached_property
    def ecommerce(self) -> AsyncEcommerce:
        return AsyncEcommerce(self._raw_client, self._server, self._auth)

    @cached_property
    def ideas(self) -> AsyncIdeas:
        return AsyncIdeas(self._raw_client, self._server, self._auth)

    @cached_property
    def image_editor(self) -> AsyncImageEditor:
        return AsyncImageEditor(self._raw_client, self._server, self._auth)

    @cached_property
    def inbox(self) -> AsyncInbox:
        return AsyncInbox(self._raw_client, self._server, self._auth)

    @cached_property
    def links(self) -> AsyncLinks:
        return AsyncLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def media(self) -> AsyncMedia:
        return AsyncMedia(self._raw_client, self._server, self._auth)

    @cached_property
    def photos(self) -> AsyncPhotos:
        return AsyncPhotos(self._raw_client, self._server, self._auth)

    @cached_property
    def post_approvals(self) -> AsyncPostApprovals:
        return AsyncPostApprovals(self._raw_client, self._server, self._auth)

    @cached_property
    def posts(self) -> AsyncPosts:
        return AsyncPosts(self._raw_client, self._server, self._auth)

    @cached_property
    def prompts(self) -> AsyncPrompts:
        return AsyncPrompts(self._raw_client, self._server, self._auth)

    @cached_property
    def queues(self) -> AsyncQueues:
        return AsyncQueues(self._raw_client, self._server, self._auth)

    @cached_property
    def report_links(self) -> AsyncReportLinks:
        return AsyncReportLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> AsyncReports:
        return AsyncReports(self._raw_client, self._server, self._auth)

    @cached_property
    def repurpose(self) -> AsyncRepurpose:
        return AsyncRepurpose(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_posts(self) -> AsyncScheduledPosts:
        return AsyncScheduledPosts(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> AsyncTasks:
        return AsyncTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def usage(self) -> AsyncUsage:
        return AsyncUsage(self._raw_client, self._server, self._auth)

    @cached_property
    def viral_trends(self) -> AsyncViralTrends:
        return AsyncViralTrends(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> AsyncWebhooksApi:
        return AsyncWebhooksApi(self._raw_client, self._server, self._auth)

    @cached_property
    def white_label(self) -> AsyncWhiteLabel:
        return AsyncWhiteLabel(self._raw_client, self._server, self._auth)

    @cached_property
    def workspaces(self) -> AsyncWorkspaces:
        return AsyncWorkspaces(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAidellyAiClient
