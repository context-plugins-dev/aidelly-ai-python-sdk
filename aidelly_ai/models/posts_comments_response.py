from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_posts_comments_response import DataPostsCommentsResponse, DataPostsCommentsResponseDict


class PostsCommentsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataPostsCommentsResponse] = UNSET
    request_id: Optional[str] = UNSET


class PostsCommentsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataPostsCommentsResponseDict]
    request_id: NotRequired[str]
