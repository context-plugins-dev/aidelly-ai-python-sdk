from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SlotQueue(SdkBaseModel):
    weekday: Optional[int] = UNSET
    hour: Optional[int] = UNSET
    minute: Optional[int] = UNSET


class SlotQueueDict(TypedDict):
    weekday: NotRequired[int]
    hour: NotRequired[int]
    minute: NotRequired[int]
