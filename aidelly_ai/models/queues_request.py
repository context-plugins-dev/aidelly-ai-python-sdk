from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_queues_request import ChannelQueuesRequest, ChannelQueuesRequestDict
from .slot_queues_request import SlotQueuesRequest, SlotQueuesRequestDict


class QueuesRequest(SdkBaseModel):
    name: str
    """Queue name"""

    slots: list[SlotQueuesRequest]
    """Time slots when queue should post"""

    timezone: Optional[str] = UNSET
    """IANA timezone ID for slot times (e.g. America/New_York)"""

    channels: Optional[list[ChannelQueuesRequest]] = UNSET
    """Channels to post to from this queue"""


class QueuesRequestDict(TypedDict):
    name: str
    slots: list[SlotQueuesRequestDict]
    timezone: NotRequired[str]
    channels: NotRequired[list[ChannelQueuesRequestDict]]
