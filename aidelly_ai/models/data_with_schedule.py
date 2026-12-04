from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_schedule import ReportSchedule, ReportScheduleDict


class DataWithSchedule(SdkBaseModel):
    schedule: Optional[ReportSchedule] = UNSET


class DataWithScheduleDict(TypedDict):
    schedule: NotRequired[ReportScheduleDict]
