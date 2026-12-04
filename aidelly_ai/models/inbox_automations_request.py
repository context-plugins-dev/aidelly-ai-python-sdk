from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.campaign_duration_days import CampaignDurationDays, CampaignDurationDaysOrInt
from .enums.match_type import MatchType, MatchTypeOrStr
from .enums.platform_aidelly_public_inbox_api import PlatformAidellyPublicInboxApiOrStr
from .enums.response_mode import ResponseMode, ResponseModeOrStr
from .enums.trigger_event import TriggerEvent, TriggerEventOrStr
from .guardrails import Guardrails, GuardrailsDict


class InboxAutomationsRequest(SdkBaseModel):
    platform_account_id: str = Field(alias="platformAccountId")
    """Instagram account id or Facebook Page id from the workspace's connected accounts."""

    message: str
    keyword: Optional[str] = UNSET
    """Required when triggerEvent is ``comment``."""

    match_type: MatchTypeOrStr = Field(default=MatchType.CONTAINS, alias="matchType")
    campaign_duration_days: CampaignDurationDaysOrInt = Field(
        default=CampaignDurationDays.VALUE_30, alias="campaignDurationDays"
    )
    enabled: bool = True
    trigger_event: TriggerEventOrStr = Field(default=TriggerEvent.COMMENT, alias="triggerEvent")
    response_mode: ResponseModeOrStr = Field(default=ResponseMode.TEMPLATE, alias="responseMode")
    platform: Optional[PlatformAidellyPublicInboxApiOrStr] = UNSET
    """Optional. Derived from the selected account when omitted."""

    guardrails: Optional[Guardrails] = UNSET


class InboxAutomationsRequestDict(TypedDict):
    platform_account_id: str
    message: str
    keyword: NotRequired[str]
    match_type: NotRequired[MatchTypeOrStr]
    campaign_duration_days: NotRequired[CampaignDurationDaysOrInt]
    enabled: NotRequired[bool]
    trigger_event: NotRequired[TriggerEventOrStr]
    response_mode: NotRequired[ResponseModeOrStr]
    platform: NotRequired[PlatformAidellyPublicInboxApiOrStr]
    guardrails: NotRequired[GuardrailsDict]
