from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SlotQueuesRequest(SdkBaseModel):
    weekday: int
    """0=Sunday through 6=Saturday"""

    hour: int
    minute: int


class SlotQueuesRequestDict(TypedDict):
    weekday: int
    hour: int
    minute: int
