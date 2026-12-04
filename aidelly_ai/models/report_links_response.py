from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_report_links_api import DataAidellyPublicReportLinksApi, DataAidellyPublicReportLinksApiDict


class ReportLinksResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicReportLinksApi] = UNSET
    request_id: Optional[str] = UNSET


class ReportLinksResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicReportLinksApiDict]
    request_id: NotRequired[str]
