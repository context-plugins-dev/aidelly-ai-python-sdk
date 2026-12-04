from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.media_kind import MediaKind, MediaKindOrStr


class Source(SdkBaseModel):
    platform: str
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """Optional platform account ID"""

    caption: str = ""
    hashtags: Optional[list[str]] = UNSET
    """Optional hashtags in source post"""

    link: Optional[str] = UNSET
    """Optional link in post"""

    title: Optional[str] = UNSET
    """Optional title"""

    media_kind: MediaKindOrStr = Field(default=MediaKind.NONE, alias="mediaKind")
    scheduled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="scheduledAt")
    """Optional scheduled publish time"""


class SourceDict(TypedDict):
    platform: str
    account_id: NotRequired[str]
    caption: NotRequired[str]
    hashtags: NotRequired[list[str]]
    link: NotRequired[str]
    title: NotRequired[str]
    media_kind: NotRequired[MediaKindOrStr]
    scheduled_at: NotRequired[RFC3339DateTime]
