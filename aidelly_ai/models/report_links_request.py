from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.cadence_report_links_request import CadenceReportLinksRequestOrStr
from .enums.mode_report_links_request import ModeReportLinksRequest, ModeReportLinksRequestOrStr


class ReportLinksRequest(SdkBaseModel):
    report_id: UUID
    """UUID of the report to share"""

    mode: ModeReportLinksRequestOrStr = ModeReportLinksRequest.SNAPSHOT
    """snapshot for static link, live for auto-updating"""

    cadence: OptionalNullable[CadenceReportLinksRequestOrStr] = UNSET
    """Required for live mode; update frequency"""

    expires_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Optional expiration timestamp in ISO 8601 format"""

    password: OptionalNullable[str] = UNSET
    """Optional password to protect the share link"""

    template_id: OptionalNullable[UUID] = UNSET
    """Optional report template to use for rendering"""


class ReportLinksRequestDict(TypedDict):
    report_id: UUID
    mode: ModeReportLinksRequestOrStr
    cadence: NotRequired[CadenceReportLinksRequestOrStr | None]
    expires_at: NotRequired[RFC3339DateTime | None]
    password: NotRequired[str | None]
    template_id: NotRequired[UUID | None]
