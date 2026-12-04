from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transform import Transform, TransformDict


class Channel(SdkBaseModel):
    platform: Optional[str] = UNSET
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    transform: Optional[Transform] = UNSET


class ChannelDict(TypedDict):
    platform: NotRequired[str]
    account_id: NotRequired[str]
    transform: NotRequired[TransformDict]
