from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report import Report, ReportDict


class DataReportsResponse(SdkBaseModel):
    report: Optional[Report] = UNSET


class DataReportsResponseDict(TypedDict):
    report: NotRequired[ReportDict]
