from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_calendar_api import DataAidellyPublicCalendarApi, DataAidellyPublicCalendarApiDict


class CalendarShareLinksResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicCalendarApi] = UNSET
    request_id: Optional[str] = UNSET


class CalendarShareLinksResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicCalendarApiDict]
    request_id: NotRequired[str]
