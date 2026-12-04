from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transform_channel import TransformChannel, TransformChannelDict


class ChannelDestinationPresetsRequest(SdkBaseModel):
    platform: str
    account_id: str = Field(alias="accountId")
    transform: Optional[TransformChannel] = UNSET


class ChannelDestinationPresetsRequestDict(TypedDict):
    platform: str
    account_id: str
    transform: NotRequired[TransformChannelDict]
