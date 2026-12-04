from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.cadence_aidelly_public_reports_api import CadenceAidellyPublicReportsApiOrStr


class ReportSchedule(SdkBaseModel):
    id: UUID
    name: str
    """Schedule name, unique per workspace (seeded from the source report's title unless overridden at creation)"""

    template_id: OptionalNullable[UUID] = UNSET
    """Report template the schedule renders with, if any"""

    sections: OptionalNullable[list[str]] = UNSET
    """Report section identifiers (copied from the seed report)"""

    commentary: OptionalNullable[str] = UNSET
    """Commentary copied from the seed report"""

    last_run_at: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO 8601 datetime of the last completed send"""

    cadence: CadenceAidellyPublicReportsApiOrStr
    """Schedule frequency"""

    recipient_emails: list[EmailStr]
    """List of email addresses to send reports to"""

    next_run_at: RFC3339DateTime
    """ISO 8601 datetime of next scheduled send"""

    active: bool
    """Whether this schedule is active (false means soft-deleted)"""

    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime


class ReportScheduleDict(TypedDict):
    id: UUID
    name: str
    template_id: NotRequired[UUID | None]
    sections: NotRequired[list[str] | None]
    commentary: NotRequired[str | None]
    last_run_at: NotRequired[RFC3339DateTime | None]
    cadence: CadenceAidellyPublicReportsApiOrStr
    recipient_emails: list[EmailStr]
    next_run_at: RFC3339DateTime
    active: bool
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
