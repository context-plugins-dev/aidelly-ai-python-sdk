from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RepurposeMedium(str, Enum):
    TWITTER = "twitter"
    INSTAGRAM = "instagram"
    LINKEDIN = "linkedin"
    TIKTOK = "tiktok"
    YOUTUBE = "youtube"
    PINTEREST = "pinterest"
    THREADS = "threads"
    FACEBOOK = "facebook"
    SUBSTACK_NEWSLETTER = "substack_newsletter"
    SUBSTACK_NOTE = "substack_note"
    REDDIT_THREAD = "reddit_thread"
    NEWSLETTER = "newsletter"
    EMAIL = "email"
    PODCAST = "podcast"
    LEAD_RESOURCE = "lead_resource"
    CASE_STUDY = "case_study"
    BLUESKY = "bluesky"
    MASTODON = "mastodon"
    GOOGLE_BUSINESS = "google_business"

    __str__ = str.__str__


RepurposeMediumOrStr: TypeAlias = Annotated[RepurposeMedium | str, open_enum_validator(RepurposeMedium)]
