from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DerivedPost(SdkBaseModel):
    platform: Optional[str] = UNSET
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    caption: Optional[str] = UNSET
    hashtags: Optional[list[str]] = UNSET
    link: Optional[str] = UNSET
    title: Optional[str] = UNSET
    media_kind: Optional[str] = Field(default=UNSET, alias="mediaKind")
    scheduled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="scheduledAt")


class DerivedPostDict(TypedDict):
    platform: NotRequired[str]
    account_id: NotRequired[str]
    caption: NotRequired[str]
    hashtags: NotRequired[list[str]]
    link: NotRequired[str]
    title: NotRequired[str]
    media_kind: NotRequired[str]
    scheduled_at: NotRequired[RFC3339DateTime]
