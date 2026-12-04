from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class NextScheduledPost(SdkBaseModel):
    """The next upcoming scheduled post (not bounded to today)."""

    id: Optional[str] = UNSET
    platform: Optional[str] = UNSET
    scheduled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="scheduledAt")


class NextScheduledPostDict(TypedDict):
    id: NotRequired[str]
    platform: NotRequired[str]
    scheduled_at: NotRequired[RFC3339DateTime]
