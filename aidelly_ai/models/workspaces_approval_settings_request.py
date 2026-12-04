from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspacesApprovalSettingsRequest(SdkBaseModel):
    require_member_approval: Optional[bool] = Field(default=UNSET, alias="requireMemberApproval")
    require_owner_review: Optional[bool] = Field(default=UNSET, alias="requireOwnerReview")
    """Hold posts created by the workspace owner for explicit owner approval."""


class WorkspacesApprovalSettingsRequestDict(TypedDict):
    require_member_approval: NotRequired[bool]
    require_owner_review: NotRequired[bool]
