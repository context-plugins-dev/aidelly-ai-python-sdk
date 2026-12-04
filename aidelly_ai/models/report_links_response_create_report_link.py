from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_report_links_response import DataReportLinksResponse, DataReportLinksResponseDict


class ReportLinksResponseCreateReportLink(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataReportLinksResponse] = UNSET
    request_id: Optional[str] = UNSET


class ReportLinksResponseCreateReportLinkDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataReportLinksResponseDict]
    request_id: NotRequired[str]
