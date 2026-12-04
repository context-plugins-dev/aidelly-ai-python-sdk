from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .channel_aidelly_public_queues_api import ChannelAidellyPublicQueuesApi, ChannelAidellyPublicQueuesApiDict
from .slot_queue import SlotQueue, SlotQueueDict


class QueueData(SdkBaseModel):
    id: Optional[UUID] = UNSET
    name: Optional[str] = UNSET
    timezone: Optional[str] = UNSET
    paused: Optional[bool] = UNSET
    recycle: Optional[bool] = UNSET
    shuffle: Optional[bool] = UNSET
    slots: Optional[list[SlotQueue]] = UNSET
    channels: Optional[list[ChannelAidellyPublicQueuesApi]] = UNSET
    next_slot_at: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="nextSlotAt")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")


class QueueDataDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str]
    timezone: NotRequired[str]
    paused: NotRequired[bool]
    recycle: NotRequired[bool]
    shuffle: NotRequired[bool]
    slots: NotRequired[list[SlotQueueDict]]
    channels: NotRequired[list[ChannelAidellyPublicQueuesApiDict]]
    next_slot_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
