from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class AnalyticsInsightsRequest(SdkBaseModel):
    platforms: Optional[list[str]] = UNSET
    """Platforms to analyze for insights."""

    regenerate: Optional[bool] = UNSET
    """If true, force regeneration even if insights exist."""

    coach: bool = False
    """Opt in to the AI period coach: patterns across the period's posts (what to repeat, change, and test next). Costs
    12 AI credits per run, charged to the API key's user. Default false keeps the free rule-based insights. Needs enough
    published posts; with too little data, or while the coach is not enabled, the response is the rule-based insights
    plus ``coachUnavailable`` and nothing is charged."""

    date_from: Optional[Date] = UNSET
    """Coach only. First day (YYYY-MM-DD). Defaults to 30 days before date_to; the range is at most 90 days."""

    date_to: Optional[Date] = UNSET
    """Coach only. Last day (YYYY-MM-DD, not in the future). Defaults to today (UTC)."""

    platform: Optional[str] = UNSET
    """Coach only. Limit the coach to one platform (e.g. instagram, x). When omitted and ``platforms`` has exactly one
    entry, that entry is used; otherwise the coach runs across all platforms."""


class AnalyticsInsightsRequestDict(TypedDict):
    platforms: NotRequired[list[str]]
    regenerate: NotRequired[bool]
    coach: NotRequired[bool]
    date_from: NotRequired[Date]
    date_to: NotRequired[Date]
    platform: NotRequired[str]
