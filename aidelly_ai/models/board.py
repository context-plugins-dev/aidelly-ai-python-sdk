from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Board(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    privacy: Optional[str] = UNSET


class BoardDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    privacy: NotRequired[str]
