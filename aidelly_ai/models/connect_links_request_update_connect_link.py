from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectLinksRequestUpdateConnectLink(SdkBaseModel):
    title: Optional[str] = UNSET
    is_enabled: Optional[bool] = UNSET


class ConnectLinksRequestUpdateConnectLinkDict(TypedDict):
    title: NotRequired[str]
    is_enabled: NotRequired[bool]
