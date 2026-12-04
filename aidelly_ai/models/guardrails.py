from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .quiet_hours import QuietHours, QuietHoursDict


class Guardrails(SdkBaseModel):
    max_replies_per_conversation_per_day: Optional[int] = Field(default=UNSET, alias="maxRepliesPerConversationPerDay")
    handoff_keywords: Optional[list[str]] = Field(default=UNSET, alias="handoffKeywords")
    quiet_hours: Optional[QuietHours] = Field(default=UNSET, alias="quietHours")


class GuardrailsDict(TypedDict):
    max_replies_per_conversation_per_day: NotRequired[int]
    handoff_keywords: NotRequired[list[str]]
    quiet_hours: NotRequired[QuietHoursDict]
