from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAidellyPublicCalendarApi(SdkBaseModel):
    deleted: Optional[bool] = UNSET
    share_link_id: Optional[UUID] = UNSET


class DataAidellyPublicCalendarApiDict(TypedDict):
    deleted: NotRequired[bool]
    share_link_id: NotRequired[UUID]
