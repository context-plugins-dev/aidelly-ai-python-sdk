from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .activity_event import ActivityEvent, ActivityEventDict


class DataAidellyPublicActivityApi(SdkBaseModel):
    events: Optional[list[ActivityEvent]] = UNSET
    has_more: Optional[bool] = UNSET
    """True when further pages are available."""

    next_cursor: OptionalNullable[str] = UNSET
    """Pass as ``cursor`` to fetch the next page. Null on the last page."""


class DataAidellyPublicActivityApiDict(TypedDict):
    events: NotRequired[list[ActivityEventDict]]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
