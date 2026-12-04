from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApprovalSettingsResponse(SdkBaseModel):
    require_member_approval: Optional[bool] = Field(default=UNSET, alias="requireMemberApproval")
    require_owner_review: Optional[bool] = Field(default=UNSET, alias="requireOwnerReview")
    required_approver_ids: Optional[list[UUID]] = Field(default=UNSET, alias="requiredApproverIds")
    approvals_default_tab: Optional[str] = Field(default=UNSET, alias="approvalsDefaultTab")
    can_edit: Optional[bool] = Field(default=UNSET, alias="canEdit")
    can_edit_owner_review: Optional[bool] = Field(default=UNSET, alias="canEditOwnerReview")


class ApprovalSettingsResponseDict(TypedDict):
    require_member_approval: NotRequired[bool]
    require_owner_review: NotRequired[bool]
    required_approver_ids: NotRequired[list[UUID]]
    approvals_default_tab: NotRequired[str]
    can_edit: NotRequired[bool]
    can_edit_owner_review: NotRequired[bool]
