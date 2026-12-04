from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QuietHours(SdkBaseModel):
    start: str
    end: str
    timezone: str


class QuietHoursDict(TypedDict):
    start: str
    end: str
    timezone: str
