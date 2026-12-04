from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .dm_automation import DmAutomation, DmAutomationDict


class Post(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """Unique client-side ID for deduping retries"""

    platform: Optional[str] = UNSET
    """Social platform"""

    account_id: OptionalNullable[str] = Field(default=UNSET, alias="accountId")
    """Platform account ID"""

    scheduled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="scheduledAt")
    """ISO 8601 datetime with offset"""

    timezone: str = "UTC"
    title: Optional[str] = UNSET
    caption: Optional[str] = UNSET
    hashtags: Optional[list[str]] = UNSET
    mentions: Optional[list[str]] = UNSET
    media_url: OptionalNullable[str] = Field(default=UNSET, alias="mediaUrl")
    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    first_comment: OptionalNullable[str] = Field(default=UNSET, alias="firstComment")
    dm_automation: OptionalNullable[DmAutomation] = Field(default=UNSET, alias="dmAutomation")


class PostDict(TypedDict):
    client_id: NotRequired[str]
    platform: NotRequired[str]
    account_id: NotRequired[str | None]
    scheduled_at: NotRequired[RFC3339DateTime]
    timezone: NotRequired[str]
    title: NotRequired[str]
    caption: NotRequired[str]
    hashtags: NotRequired[list[str]]
    mentions: NotRequired[list[str]]
    media_url: NotRequired[str | None]
    content_type: NotRequired[str]
    first_comment: NotRequired[str | None]
    dm_automation: NotRequired[DmAutomationDict | None]
