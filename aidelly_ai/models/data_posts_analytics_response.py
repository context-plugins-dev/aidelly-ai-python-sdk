from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .daily_series import DailySeries, DailySeriesDict
from .metrics import Metrics, MetricsDict


class DataPostsAnalyticsResponse(SdkBaseModel):
    post_id: Optional[UUID] = UNSET
    platform: Optional[str] = UNSET
    """Social platform (twitter, instagram, linkedin, etc.)"""

    provider_post_id: OptionalNullable[str] = UNSET
    """Platform-specific post ID; null if not yet published"""

    metrics: OptionalNullable[Metrics] = UNSET
    """Aggregate metrics (null if post not published)"""

    last_synced_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Timestamp of last analytics sync"""

    daily_series: Optional[list[DailySeries]] = UNSET
    """Daily breakdown (only if granularity=daily and from/to provided)"""


class DataPostsAnalyticsResponseDict(TypedDict):
    post_id: NotRequired[UUID]
    platform: NotRequired[str]
    provider_post_id: NotRequired[str | None]
    metrics: NotRequired[MetricsDict | None]
    last_synced_at: NotRequired[RFC3339DateTime | None]
    daily_series: NotRequired[list[DailySeriesDict]]
