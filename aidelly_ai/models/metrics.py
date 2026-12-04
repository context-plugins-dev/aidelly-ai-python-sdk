from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Metrics(SdkBaseModel):
    """Aggregate metrics (null if post not published)"""

    views: OptionalNullable[int] = UNSET
    impressions: OptionalNullable[int] = UNSET
    likes: OptionalNullable[int] = UNSET
    comments: OptionalNullable[int] = UNSET
    shares: OptionalNullable[int] = UNSET
    saves: OptionalNullable[int] = UNSET
    clicks: OptionalNullable[int] = UNSET


class MetricsDict(TypedDict):
    views: NotRequired[int | None]
    impressions: NotRequired[int | None]
    likes: NotRequired[int | None]
    comments: NotRequired[int | None]
    shares: NotRequired[int | None]
    saves: NotRequired[int | None]
    clicks: NotRequired[int | None]
