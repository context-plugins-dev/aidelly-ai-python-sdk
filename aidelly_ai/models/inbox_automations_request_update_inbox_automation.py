from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.campaign_duration_days import CampaignDurationDaysOrInt
from .enums.match_type import MatchTypeOrStr
from .enums.platform_inbox_automations_request import PlatformInboxAutomationsRequestOrStr
from .enums.response_mode import ResponseModeOrStr
from .enums.trigger_event import TriggerEventOrStr
from .guardrails import Guardrails, GuardrailsDict


class InboxAutomationsRequestUpdateInboxAutomation(SdkBaseModel):
    platform_account_id: Optional[str] = Field(default=UNSET, alias="platformAccountId")
    keyword: Optional[str] = UNSET
    match_type: Optional[MatchTypeOrStr] = Field(default=UNSET, alias="matchType")
    message: Optional[str] = UNSET
    campaign_duration_days: Optional[CampaignDurationDaysOrInt] = Field(default=UNSET, alias="campaignDurationDays")
    enabled: Optional[bool] = UNSET
    trigger_event: Optional[TriggerEventOrStr] = Field(default=UNSET, alias="triggerEvent")
    response_mode: Optional[ResponseModeOrStr] = Field(default=UNSET, alias="responseMode")
    platform: Optional[PlatformInboxAutomationsRequestOrStr] = UNSET
    """Optional. Checked against the selected account rather than stored directly."""

    guardrails: Optional[Guardrails] = UNSET


class InboxAutomationsRequestUpdateInboxAutomationDict(TypedDict):
    platform_account_id: NotRequired[str]
    keyword: NotRequired[str]
    match_type: NotRequired[MatchTypeOrStr]
    message: NotRequired[str]
    campaign_duration_days: NotRequired[CampaignDurationDaysOrInt]
    enabled: NotRequired[bool]
    trigger_event: NotRequired[TriggerEventOrStr]
    response_mode: NotRequired[ResponseModeOrStr]
    platform: NotRequired[PlatformInboxAutomationsRequestOrStr]
    guardrails: NotRequired[GuardrailsDict]
