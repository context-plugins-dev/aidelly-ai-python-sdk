from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAidellyPublicApprovalSettingsApi(SdkBaseModel):
    require_member_approval: Optional[bool] = Field(default=UNSET, alias="requireMemberApproval")
    require_owner_review: Optional[bool] = Field(default=UNSET, alias="requireOwnerReview")
    """When true, posts created by the workspace owner wait for explicit owner approval."""

    can_edit: Optional[bool] = Field(default=UNSET, alias="canEdit")
    can_edit_owner_review: Optional[bool] = Field(default=UNSET, alias="canEditOwnerReview")


class DataAidellyPublicApprovalSettingsApiDict(TypedDict):
    require_member_approval: NotRequired[bool]
    require_owner_review: NotRequired[bool]
    can_edit: NotRequired[bool]
    can_edit_owner_review: NotRequired[bool]
