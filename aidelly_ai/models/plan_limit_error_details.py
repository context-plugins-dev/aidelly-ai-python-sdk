from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class PlanLimitErrorDetails(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    limit_key: str
    plan_tier: str
    current_usage: int | None
    limit: int | None
    reset_at: RFC3339DateTime | None
    recommended_plan: str | None
    upgrade_url: str


class PlanLimitErrorDetailsDict(TypedDict):
    limit_key: str
    plan_tier: str
    current_usage: int | None
    limit: int | None
    reset_at: RFC3339DateTime | None
    recommended_plan: str | None
    upgrade_url: str
