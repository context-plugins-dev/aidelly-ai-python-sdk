from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind import KindOrStr


class RecycleEntry(SdkBaseModel):
    kind: KindOrStr
    offset_seconds: int
    """Seconds after the source publishes when this recycle fires."""


class RecycleEntryDict(TypedDict):
    kind: KindOrStr
    offset_seconds: int
