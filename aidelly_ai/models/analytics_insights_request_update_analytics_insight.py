from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class AnalyticsInsightsRequestUpdateAnalyticsInsight(SdkBaseModel):
    insight_id: Optional[str] = Field(default=UNSET, alias="insightId")
    """ID of the insight to act upon."""

    action: Optional[ActionOrStr] = UNSET
    """Action to perform."""


class AnalyticsInsightsRequestUpdateAnalyticsInsightDict(TypedDict):
    insight_id: NotRequired[str]
    action: NotRequired[ActionOrStr]
