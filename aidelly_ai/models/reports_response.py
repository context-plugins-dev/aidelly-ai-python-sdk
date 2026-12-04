from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_reports_api import DataAidellyPublicReportsApi, DataAidellyPublicReportsApiDict


class ReportsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicReportsApi] = UNSET
    request_id: Optional[UUID] = UNSET


class ReportsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicReportsApiDict]
    request_id: NotRequired[UUID]
