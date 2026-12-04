from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .channel_preset import ChannelPreset, ChannelPresetDict


class PresetData(SdkBaseModel):
    id: Optional[UUID] = UNSET
    name: Optional[str] = UNSET
    enabled: Optional[bool] = UNSET
    channels: Optional[list[ChannelPreset]] = UNSET
    defaults: Optional[dict[str, Any]] = UNSET
    last_applied_at: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastAppliedAt")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")


class PresetDataDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str]
    enabled: NotRequired[bool]
    channels: NotRequired[list[ChannelPresetDict]]
    defaults: NotRequired[dict[str, Any]]
    last_applied_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
