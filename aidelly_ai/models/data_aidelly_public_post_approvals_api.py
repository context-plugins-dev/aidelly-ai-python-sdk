from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.viewer_role import ViewerRoleOrStr
from .pending_approval_post import PendingApprovalPost, PendingApprovalPostDict


class DataAidellyPublicPostApprovalsApi(SdkBaseModel):
    posts: Optional[list[PendingApprovalPost]] = UNSET
    can_review: Optional[bool] = Field(default=UNSET, alias="canReview")
    viewer_role: Optional[ViewerRoleOrStr] = Field(default=UNSET, alias="viewerRole")


class DataAidellyPublicPostApprovalsApiDict(TypedDict):
    posts: NotRequired[list[PendingApprovalPostDict]]
    can_review: NotRequired[bool]
    viewer_role: NotRequired[ViewerRoleOrStr]
