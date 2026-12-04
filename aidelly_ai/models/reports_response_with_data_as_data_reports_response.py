from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_reports_response import DataReportsResponse, DataReportsResponseDict


class ReportsResponseWithDataAsDataReportsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataReportsResponse] = UNSET
    request_id: Optional[UUID] = UNSET


class ReportsResponseWithDataAsDataReportsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataReportsResponseDict]
    request_id: NotRequired[UUID]
