from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.account_type import AccountTypeOrStr
from .enums.platform import PlatformOrStr


class PublicAccount(SdkBaseModel):
    id: Optional[str] = UNSET
    """The account ID to pass as ``account_id`` when creating a post. For Facebook Pages and Instagram business accounts
    this is the platform's page/account ID. For LinkedIn companies this is the organization ID. For other platforms
    (TikTok, Twitter, YouTube) this is the connection UUID."""

    connection_id: Optional[UUID] = UNSET
    """UUID of the parent social connection this account belongs to."""

    platform: Optional[PlatformOrStr] = UNSET
    """Supported platform identifier. ``twitter`` and ``x`` map to the same surface; responses always normalize to
    ``twitter``. ``google_business`` posts target a single Google Business Profile location identified by
    ``platform_specific.locationName``. ``mastodon`` accounts are per-instance — the connected account carries its own
    ``instance_url``."""

    account_type: Optional[AccountTypeOrStr] = UNSET
    """- ``personal`` — personal user account (LinkedIn personal, TikTok, Twitter, YouTube, Bluesky, Threads, Pinterest)
    - ``page`` — Facebook Page
    - ``business`` — Instagram Business account
    - ``company`` — LinkedIn Company page
    - ``organization`` — Reserved for legacy LinkedIn organizations
    - ``location`` — Google Business Profile location"""

    name: Optional[str] = UNSET
    """Display name of the account or page."""

    username: OptionalNullable[str] = UNSET
    """Platform username or handle, if available."""

    profile_picture_url: OptionalNullable[str] = UNSET
    """Profile picture URL, if available."""

    is_default: Optional[bool] = UNSET
    """Whether this is the default account for its platform."""

    can_publish: Optional[bool] = UNSET
    """Whether the connection has publish permissions."""


class PublicAccountDict(TypedDict):
    id: NotRequired[str]
    connection_id: NotRequired[UUID]
    platform: NotRequired[PlatformOrStr]
    account_type: NotRequired[AccountTypeOrStr]
    name: NotRequired[str]
    username: NotRequired[str | None]
    profile_picture_url: NotRequired[str | None]
    is_default: NotRequired[bool]
    can_publish: NotRequired[bool]
