from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.cadence import CadenceOrStr
from .enums.mode_aidelly_public_report_links_api import ModeAidellyPublicReportLinksApiOrStr


class ReportLink(SdkBaseModel):
    id: Optional[UUID] = UNSET
    report_id: Optional[UUID] = UNSET
    mode: Optional[ModeAidellyPublicReportLinksApiOrStr] = UNSET
    cadence: OptionalNullable[CadenceOrStr] = UNSET
    template_id: OptionalNullable[UUID] = UNSET
    url: Optional[str] = UNSET
    """Full shareable URL for the report"""

    has_password: Optional[bool] = UNSET
    expires_at: OptionalNullable[RFC3339DateTime] = UNSET
    view_count: Optional[int] = UNSET
    last_viewed_at: OptionalNullable[RFC3339DateTime] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET


class ReportLinkDict(TypedDict):
    id: NotRequired[UUID]
    report_id: NotRequired[UUID]
    mode: NotRequired[ModeAidellyPublicReportLinksApiOrStr]
    cadence: NotRequired[CadenceOrStr | None]
    template_id: NotRequired[UUID | None]
    url: NotRequired[str]
    has_password: NotRequired[bool]
    expires_at: NotRequired[RFC3339DateTime | None]
    view_count: NotRequired[int]
    last_viewed_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
