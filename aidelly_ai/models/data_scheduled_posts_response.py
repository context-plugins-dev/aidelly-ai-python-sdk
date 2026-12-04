from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_post import ScheduledPost, ScheduledPostDict


class DataScheduledPostsResponse(SdkBaseModel):
    post: Optional[ScheduledPost] = UNSET


class DataScheduledPostsResponseDict(TypedDict):
    post: NotRequired[ScheduledPostDict]
