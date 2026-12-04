from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_approval_settings_api import (
    DataAidellyPublicApprovalSettingsApi,
    DataAidellyPublicApprovalSettingsApiDict,
)


class WorkspacesApprovalSettingsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicApprovalSettingsApi] = UNSET
    request_id: Optional[str] = UNSET


class WorkspacesApprovalSettingsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicApprovalSettingsApiDict]
    request_id: NotRequired[str]
