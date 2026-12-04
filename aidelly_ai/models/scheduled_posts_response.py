from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_post import ScheduledPost, ScheduledPostDict


class ScheduledPostsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[ScheduledPost] = UNSET
    request_id: Optional[str] = UNSET


class ScheduledPostsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[ScheduledPostDict]
    request_id: NotRequired[str]
