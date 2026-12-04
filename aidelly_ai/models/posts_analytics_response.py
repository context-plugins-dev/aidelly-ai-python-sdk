from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_posts_analytics_response import DataPostsAnalyticsResponse, DataPostsAnalyticsResponseDict


class PostsAnalyticsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataPostsAnalyticsResponse] = UNSET
    request_id: Optional[str] = UNSET


class PostsAnalyticsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataPostsAnalyticsResponseDict]
    request_id: NotRequired[str]
