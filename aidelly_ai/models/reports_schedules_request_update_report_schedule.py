from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.cadence_reports_schedules_request import CadenceReportsSchedulesRequestOrStr


class ReportsSchedulesRequestUpdateReportSchedule(SdkBaseModel):
    """At least one field must be provided."""

    cadence: Optional[CadenceReportsSchedulesRequestOrStr] = UNSET
    recipient_emails: Optional[list[EmailStr]] = UNSET
    next_run_at: Optional[RFC3339DateTime] = UNSET


class ReportsSchedulesRequestUpdateReportScheduleDict(TypedDict):
    cadence: NotRequired[CadenceReportsSchedulesRequestOrStr]
    recipient_emails: NotRequired[list[EmailStr]]
    next_run_at: NotRequired[RFC3339DateTime]
