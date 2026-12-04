from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pagination import Pagination, PaginationDict
from .report_schedule import ReportSchedule, ReportScheduleDict


class DataReportsSchedulesResponse(SdkBaseModel):
    schedules: Optional[list[ReportSchedule]] = UNSET
    pagination: Optional[Pagination] = UNSET


class DataReportsSchedulesResponseDict(TypedDict):
    schedules: NotRequired[list[ReportScheduleDict]]
    pagination: NotRequired[PaginationDict]
