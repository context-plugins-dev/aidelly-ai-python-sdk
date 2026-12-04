from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_campaigns_api import DataAidellyPublicCampaignsApi, DataAidellyPublicCampaignsApiDict


class CampaignsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicCampaignsApi] = UNSET
    request_id: Optional[str] = UNSET


class CampaignsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicCampaignsApiDict]
    request_id: NotRequired[str]
