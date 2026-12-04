from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Slot(SdkBaseModel):
    weekday: Optional[int] = UNSET
    """0=Sunday through 6=Saturday"""

    hour: Optional[int] = UNSET
    minute: Optional[int] = UNSET


class SlotDict(TypedDict):
    weekday: NotRequired[int]
    hour: NotRequired[int]
    minute: NotRequired[int]
