from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status_aidelly_public_reports_api import StatusAidellyPublicReportsApiOrStr


class Report(SdkBaseModel):
    id: UUID
    title: str
    """Report name"""

    date_range_start: Date
    """Start date for analytics (ISO 8601)"""

    date_range_end: Date
    """End date for analytics (ISO 8601)"""

    snapshot: OptionalNullable[dict[str, Any]] = UNSET
    """Generated report snapshot with metrics and visualizations"""

    sections: OptionalNullable[list[str]] = UNSET
    """Report section identifiers included in the snapshot"""

    commentary: OptionalNullable[str] = UNSET
    """Free-form commentary attached to the report"""

    status: Optional[StatusAidellyPublicReportsApiOrStr] = UNSET
    """Generation status (API-created reports are ready)"""

    generated_at: OptionalNullable[RFC3339DateTime] = UNSET
    """When the snapshot was generated"""

    template_id: OptionalNullable[UUID] = UNSET
    """Template the report was created from, if any"""

    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime


class ReportDict(TypedDict):
    id: UUID
    title: str
    date_range_start: Date
    date_range_end: Date
    snapshot: NotRequired[dict[str, Any] | None]
    sections: NotRequired[list[str] | None]
    commentary: NotRequired[str | None]
    status: NotRequired[StatusAidellyPublicReportsApiOrStr]
    generated_at: NotRequired[RFC3339DateTime | None]
    template_id: NotRequired[UUID | None]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
