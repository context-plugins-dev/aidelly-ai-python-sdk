from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .approval_settings_response import ApprovalSettingsResponse, ApprovalSettingsResponseDict


class WorkspacesApprovalSettingsResponseUpdateApprovalSettings(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[ApprovalSettingsResponse] = UNSET


class WorkspacesApprovalSettingsResponseUpdateApprovalSettingsDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[ApprovalSettingsResponseDict]
