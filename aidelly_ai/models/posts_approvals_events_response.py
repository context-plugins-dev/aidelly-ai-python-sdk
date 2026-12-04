from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_posts_approvals_events_response import DataPostsApprovalsEventsResponse, DataPostsApprovalsEventsResponseDict


class PostsApprovalsEventsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataPostsApprovalsEventsResponse] = UNSET
    request_id: Optional[str] = UNSET


class PostsApprovalsEventsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataPostsApprovalsEventsResponseDict]
    request_id: NotRequired[str]
