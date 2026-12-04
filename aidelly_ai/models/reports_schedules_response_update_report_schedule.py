from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_with_schedule import DataWithSchedule, DataWithScheduleDict


class ReportsSchedulesResponseUpdateReportSchedule(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataWithSchedule] = UNSET
    request_id: Optional[UUID] = UNSET


class ReportsSchedulesResponseUpdateReportScheduleDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataWithScheduleDict]
    request_id: NotRequired[UUID]
