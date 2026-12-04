from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .post import Post, PostDict


class CalendarBulkFillRequest(SdkBaseModel):
    posts: Optional[list[Post]] = UNSET


class CalendarBulkFillRequestDict(TypedDict):
    posts: NotRequired[list[PostDict]]
