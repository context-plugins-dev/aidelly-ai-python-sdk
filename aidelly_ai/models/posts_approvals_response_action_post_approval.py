from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_posts_approvals_response import DataPostsApprovalsResponse, DataPostsApprovalsResponseDict


class PostsApprovalsResponseActionPostApproval(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataPostsApprovalsResponse] = UNSET
    request_id: Optional[str] = UNSET


class PostsApprovalsResponseActionPostApprovalDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataPostsApprovalsResponseDict]
    request_id: NotRequired[str]
