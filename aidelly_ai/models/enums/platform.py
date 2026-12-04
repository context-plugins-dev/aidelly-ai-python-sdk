from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Platform(str, Enum):
    """Supported platform identifier. ``twitter`` and ``x`` map to the same surface; responses always normalize to
    ``twitter``. ``google_business`` posts target a single Google Business Profile location identified by
    ``platform_specific.locationName``. ``mastodon`` accounts are per-instance — the connected account carries its own
    ``instance_url``."""

    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"
    LINKEDIN = "linkedin"
    TWITTER = "twitter"
    BLUESKY = "bluesky"
    THREADS = "threads"
    PINTEREST = "pinterest"
    YOUTUBE = "youtube"
    TIKTOK = "tiktok"
    GOOGLE_BUSINESS = "google_business"
    MASTODON = "mastodon"

    __str__ = str.__str__


PlatformOrStr: TypeAlias = Annotated[Platform | str, open_enum_validator(Platform)]
