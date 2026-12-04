from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .report_link import ReportLink, ReportLinkDict


class DataAidellyPublicReportLinksApi(SdkBaseModel):
    report_links: Optional[list[ReportLink]] = UNSET
    has_more: Optional[bool] = UNSET
    """Whether another page exists after this one."""

    next_cursor: OptionalNullable[str] = UNSET
    """Opaque cursor for the next page; null on the last page."""


class DataAidellyPublicReportLinksApiDict(TypedDict):
    report_links: NotRequired[list[ReportLinkDict]]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
