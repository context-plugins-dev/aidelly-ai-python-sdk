from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .medium_part import MediumPart, MediumPartDict


class Part(SdkBaseModel):
    text: str
    media: Optional[list[MediumPart]] = UNSET


class PartDict(TypedDict):
    text: str
    media: NotRequired[list[MediumPartDict]]
