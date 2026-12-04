from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_link_data import ReportLinkData, ReportLinkDataDict


class DataReportLinksResponse(SdkBaseModel):
    report_link: Optional[ReportLinkData] = UNSET


class DataReportLinksResponseDict(TypedDict):
    report_link: NotRequired[ReportLinkDataDict]
