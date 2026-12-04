from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Override(SdkBaseModel):
    text: Optional[str] = UNSET


class OverrideDict(TypedDict):
    text: NotRequired[str]
