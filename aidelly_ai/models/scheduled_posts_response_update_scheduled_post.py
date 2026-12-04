from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_scheduled_posts_response import DataScheduledPostsResponse, DataScheduledPostsResponseDict


class ScheduledPostsResponseUpdateScheduledPost(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataScheduledPostsResponse] = UNSET


class ScheduledPostsResponseUpdateScheduledPostDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataScheduledPostsResponseDict]
