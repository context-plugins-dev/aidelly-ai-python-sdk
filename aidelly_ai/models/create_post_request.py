from __future__ import annotations

from typing import Any

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .content import Content, ContentDict
from .enums.facebook_destination import FacebookDestinationOrStr
from .enums.instagram_destination import InstagramDestinationOrStr
from .enums.platform import PlatformOrStr


class CreatePostRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    instagram_destination: Optional[InstagramDestinationOrStr] = UNSET
    """Instagram-only destination. Use post for feed only, stories for Stories only, or post_stories for both feed and
    Stories."""

    facebook_destination: Optional[FacebookDestinationOrStr] = UNSET
    """Facebook-only destination. Use post for feed only, stories for a Page Story only, or post_stories for both.
    Behind the FACEBOOK_STORIES_ENABLED feature flag - requests that set it while the flag is off are rejected with a
    validation error."""

    platform: PlatformOrStr
    """Supported platform identifier. ``twitter`` and ``x`` map to the same surface; responses always normalize to
    ``twitter``. ``google_business`` posts target a single Google Business Profile location identified by
    ``platform_specific.locationName``. ``mastodon`` accounts are per-instance — the connected account carries its own
    ``instance_url``."""

    account_id: Optional[str] = UNSET
    """The account / sub-account this post should target. Format depends on platform:
      - **facebook** — Page ID (numeric string from ``/accounts``).
      - **instagram** — Instagram Business Account ID.
      - **linkedin** — connection ID for personal posts; LinkedIn organization URN for company posts.
      - **google_business** — GBP location resource name. Either fully-qualified
        ``accounts/{accountId}/locations/{locationId}`` or the relative
        ``locations/{locationId}`` form. Fetch with ``GET /accounts`` (rows where
        ``account_type: location``).
      - **twitter / bluesky / threads / tiktok / youtube / pinterest / mastodon** — single-account
        platforms; ``account_id`` is optional and ignored.

    When omitted, posts use the workspace-level default for that platform."""

    scheduled_at: Optional[RFC3339DateTime] = UNSET
    timezone: Optional[str] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET
    content: Content


class CreatePostRequestDict(TypedDict):
    instagram_destination: NotRequired[InstagramDestinationOrStr]
    facebook_destination: NotRequired[FacebookDestinationOrStr]
    platform: PlatformOrStr
    account_id: NotRequired[str]
    scheduled_at: NotRequired[RFC3339DateTime]
    timezone: NotRequired[str]
    metadata: NotRequired[dict[str, Any]]
    content: ContentDict
