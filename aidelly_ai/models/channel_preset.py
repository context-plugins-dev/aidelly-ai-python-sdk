from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChannelPreset(SdkBaseModel):
    platform: Optional[str] = UNSET
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    transform: Optional[dict[str, Any]] = UNSET


class ChannelPresetDict(TypedDict):
    platform: NotRequired[str]
    account_id: NotRequired[str]
    transform: NotRequired[dict[str, Any]]
