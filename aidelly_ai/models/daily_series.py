from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel


class DailySeries(SdkBaseModel):
    date: Optional[Date] = UNSET
    views: OptionalNullable[int] = UNSET
    impressions: OptionalNullable[int] = UNSET
    likes: OptionalNullable[int] = UNSET
    comments: OptionalNullable[int] = UNSET
    shares: OptionalNullable[int] = UNSET
    saves: OptionalNullable[int] = UNSET
    clicks: OptionalNullable[int] = UNSET


class DailySeriesDict(TypedDict):
    date: NotRequired[Date]
    views: NotRequired[int | None]
    impressions: NotRequired[int | None]
    likes: NotRequired[int | None]
    comments: NotRequired[int | None]
    shares: NotRequired[int | None]
    saves: NotRequired[int | None]
    clicks: NotRequired[int | None]
