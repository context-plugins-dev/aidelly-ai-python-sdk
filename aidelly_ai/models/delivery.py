from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr


class Delivery(SdkBaseModel):
    state: Optional[StateOrStr] = UNSET
    confirmed: Optional[bool] = UNSET
    """Always false on create; confirm via GET /posts/{id}."""

    poll_after_seconds: Optional[int] = UNSET


class DeliveryDict(TypedDict):
    state: NotRequired[StateOrStr]
    confirmed: NotRequired[bool]
    poll_after_seconds: NotRequired[int]
