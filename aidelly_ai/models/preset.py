from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .channel import Channel, ChannelDict
from .defaults import Defaults, DefaultsDict


class Preset(SdkBaseModel):
    id: Optional[UUID] = UNSET
    name: Optional[str] = UNSET
    enabled: Optional[bool] = UNSET
    channels: Optional[list[Channel]] = UNSET
    defaults: Optional[Defaults] = UNSET
    last_applied_at: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastAppliedAt")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")


class PresetDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str]
    enabled: NotRequired[bool]
    channels: NotRequired[list[ChannelDict]]
    defaults: NotRequired[DefaultsDict]
    last_applied_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
