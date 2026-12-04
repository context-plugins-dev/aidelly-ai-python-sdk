from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_agency_overview_response import DataAgencyOverviewResponse, DataAgencyOverviewResponseDict


class AgencyOverviewResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAgencyOverviewResponse] = UNSET
    request_id: Optional[str] = UNSET


class AgencyOverviewResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAgencyOverviewResponseDict]
    request_id: NotRequired[str]
