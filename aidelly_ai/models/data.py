from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_account import PublicAccount, PublicAccountDict


class Data(SdkBaseModel):
    accounts: Optional[list[PublicAccount]] = UNSET
    count: Optional[int] = UNSET


class DataDict(TypedDict):
    accounts: NotRequired[list[PublicAccountDict]]
    count: NotRequired[int]
