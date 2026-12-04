from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_reports_schedules_response import DataReportsSchedulesResponse, DataReportsSchedulesResponseDict


class ReportsSchedulesResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataReportsSchedulesResponse] = UNSET
    request_id: Optional[UUID] = UNSET


class ReportsSchedulesResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataReportsSchedulesResponseDict]
    request_id: NotRequired[UUID]
