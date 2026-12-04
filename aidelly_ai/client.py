from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import Accounts
from .apis.activity import Activity
from .apis.analytics import Analytics
from .apis.approval_settings import ApprovalSettings
from .apis.approvals import Approvals
from .apis.automations import Automations
from .apis.bio import Bio
from .apis.brand import Brand
from .apis.brand_interview import BrandInterview
from .apis.calendar import Calendar
from .apis.campaigns import Campaigns
from .apis.client_review_links import ClientReviewLinks
from .apis.competitors import Competitors
from .apis.connect_links import ConnectLinks
from .apis.connections import Connections
from .apis.creators import Creators
from .apis.destination_presets import DestinationPresets
from .apis.drafts import Drafts
from .apis.ecommerce import Ecommerce
from .apis.ideas import Ideas
from .apis.image_editor import ImageEditor
from .apis.inbox import Inbox
from .apis.links import Links
from .apis.media import Media
from .apis.photos import Photos
from .apis.post_approvals import PostApprovals
from .apis.posts import Posts
from .apis.prompts import Prompts
from .apis.queues import Queues
from .apis.report_links import ReportLinks
from .apis.reports import Reports
from .apis.repurpose import Repurpose
from .apis.scheduled_posts import ScheduledPosts
from .apis.tasks import Tasks
from .apis.usage import Usage
from .apis.viral_trends import ViralTrends
from .apis.webhooks_api import WebhooksApi
from .apis.white_label import WhiteLabel
from .apis.workspaces import Workspaces
from .auth import AuthSchemes, Oauth2Scope
from .base_client import DEFAULT_TIMEOUT, BaseAidellyAiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AuthorizationCodeCredentials,
    AuthorizationCodeCredentialsOrDict,
    AuthorizationCodeTokenSource,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    OAuth2RefreshableScheme,
    RawClient,
    RefreshableTokenSource,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    client_secret_basic,
    param,
)
from .server.server_config import ServerConfigOrDict


class AidellyAiClient(BaseAidellyAiClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
        oauth2: AuthorizationCodeCredentialsOrDict[Oauth2Scope] | None = None,
        oauth2_token_source: RefreshableTokenSource[AuthorizationCodeCredentials[Oauth2Scope]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            oauth2=(
                OAuth2RefreshableScheme(
                    credentials=AuthorizationCodeCredentials[Oauth2Scope].coerce(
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
                        else AuthorizationCodeTokenSource[Oauth2Scope](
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
    def accounts(self) -> Accounts:
        return Accounts(self._raw_client, self._server, self._auth)

    @cached_property
    def activity(self) -> Activity:
        return Activity(self._raw_client, self._server, self._auth)

    @cached_property
    def analytics(self) -> Analytics:
        return Analytics(self._raw_client, self._server, self._auth)

    @cached_property
    def approval_settings(self) -> ApprovalSettings:
        return ApprovalSettings(self._raw_client, self._server, self._auth)

    @cached_property
    def approvals(self) -> Approvals:
        return Approvals(self._raw_client, self._server, self._auth)

    @cached_property
    def automations(self) -> Automations:
        return Automations(self._raw_client, self._server, self._auth)

    @cached_property
    def bio(self) -> Bio:
        return Bio(self._raw_client, self._server, self._auth)

    @cached_property
    def brand(self) -> Brand:
        return Brand(self._raw_client, self._server, self._auth)

    @cached_property
    def brand_interview(self) -> BrandInterview:
        return BrandInterview(self._raw_client, self._server, self._auth)

    @cached_property
    def calendar(self) -> Calendar:
        return Calendar(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> Campaigns:
        return Campaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def client_review_links(self) -> ClientReviewLinks:
        return ClientReviewLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def competitors(self) -> Competitors:
        return Competitors(self._raw_client, self._server, self._auth)

    @cached_property
    def connect_links(self) -> ConnectLinks:
        return ConnectLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> Connections:
        return Connections(self._raw_client, self._server, self._auth)

    @cached_property
    def creators(self) -> Creators:
        return Creators(self._raw_client, self._server, self._auth)

    @cached_property
    def destination_presets(self) -> DestinationPresets:
        return DestinationPresets(self._raw_client, self._server, self._auth)

    @cached_property
    def drafts(self) -> Drafts:
        return Drafts(self._raw_client, self._server, self._auth)

    @cached_property
    def ecommerce(self) -> Ecommerce:
        return Ecommerce(self._raw_client, self._server, self._auth)

    @cached_property
    def ideas(self) -> Ideas:
        return Ideas(self._raw_client, self._server, self._auth)

    @cached_property
    def image_editor(self) -> ImageEditor:
        return ImageEditor(self._raw_client, self._server, self._auth)

    @cached_property
    def inbox(self) -> Inbox:
        return Inbox(self._raw_client, self._server, self._auth)

    @cached_property
    def links(self) -> Links:
        return Links(self._raw_client, self._server, self._auth)

    @cached_property
    def media(self) -> Media:
        return Media(self._raw_client, self._server, self._auth)

    @cached_property
    def photos(self) -> Photos:
        return Photos(self._raw_client, self._server, self._auth)

    @cached_property
    def post_approvals(self) -> PostApprovals:
        return PostApprovals(self._raw_client, self._server, self._auth)

    @cached_property
    def posts(self) -> Posts:
        return Posts(self._raw_client, self._server, self._auth)

    @cached_property
    def prompts(self) -> Prompts:
        return Prompts(self._raw_client, self._server, self._auth)

    @cached_property
    def queues(self) -> Queues:
        return Queues(self._raw_client, self._server, self._auth)

    @cached_property
    def report_links(self) -> ReportLinks:
        return ReportLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> Reports:
        return Reports(self._raw_client, self._server, self._auth)

    @cached_property
    def repurpose(self) -> Repurpose:
        return Repurpose(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_posts(self) -> ScheduledPosts:
        return ScheduledPosts(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> Tasks:
        return Tasks(self._raw_client, self._server, self._auth)

    @cached_property
    def usage(self) -> Usage:
        return Usage(self._raw_client, self._server, self._auth)

    @cached_property
    def viral_trends(self) -> ViralTrends:
        return ViralTrends(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> WebhooksApi:
        return WebhooksApi(self._raw_client, self._server, self._auth)

    @cached_property
    def white_label(self) -> WhiteLabel:
        return WhiteLabel(self._raw_client, self._server, self._auth)

    @cached_property
    def workspaces(self) -> Workspaces:
        return Workspaces(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AidellyAiClient
