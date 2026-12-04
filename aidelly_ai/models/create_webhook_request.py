from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event import EventOrStr


class CreateWebhookRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    url: str
    events: Optional[list[EventOrStr]] = UNSET
    secret: Optional[str] = UNSET
    description: Optional[str] = UNSET


class CreateWebhookRequestDict(TypedDict):
    url: str
    events: NotRequired[list[EventOrStr]]
    secret: NotRequired[str]
    description: NotRequired[str]
