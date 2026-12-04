from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Credits(SdkBaseModel):
    used: Optional[int] = UNSET
    allocation: OptionalNullable[int] = UNSET


class CreditsDict(TypedDict):
    used: NotRequired[int]
    allocation: NotRequired[int | None]
