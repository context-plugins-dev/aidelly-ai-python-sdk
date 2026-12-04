from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.cadence_reports_schedules_request import CadenceReportsSchedulesRequestOrStr


class ReportsSchedulesRequest(SdkBaseModel):
    report_id: UUID
    cadence: CadenceReportsSchedulesRequestOrStr
    recipient_emails: list[EmailStr]
    next_run_at: Optional[RFC3339DateTime] = UNSET
    """ISO 8601 datetime. If omitted, auto-calculated based on cadence."""

    name: Optional[str] = UNSET
    """Schedule name, unique per workspace. Defaults to the seed report's title; a duplicate name returns 409
    PUBLIC_API_SCHEDULE_NAME_CONFLICT."""


class ReportsSchedulesRequestDict(TypedDict):
    report_id: UUID
    cadence: CadenceReportsSchedulesRequestOrStr
    recipient_emails: list[EmailStr]
    next_run_at: NotRequired[RFC3339DateTime]
    name: NotRequired[str]
