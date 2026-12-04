from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_post_delete_response import ScheduledPostDeleteResponse, ScheduledPostDeleteResponseDict


class ScheduledPostsResponseCancelScheduledPost(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[ScheduledPostDeleteResponse] = UNSET


class ScheduledPostsResponseCancelScheduledPostDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[ScheduledPostDeleteResponseDict]
