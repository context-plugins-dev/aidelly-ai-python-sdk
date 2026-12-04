from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectLinksRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    password: Optional[str] = UNSET
    """Optional password to protect the connect link"""


class ConnectLinksRequestDict(TypedDict):
    title: NotRequired[str]
    password: NotRequired[str]
