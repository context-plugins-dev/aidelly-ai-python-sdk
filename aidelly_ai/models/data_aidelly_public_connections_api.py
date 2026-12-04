from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAidellyPublicConnectionsApi(SdkBaseModel):
    connections: Optional[list[dict[str, Any]]] = UNSET
    count: Optional[int] = UNSET


class DataAidellyPublicConnectionsApiDict(TypedDict):
    connections: NotRequired[list[dict[str, Any]]]
    count: NotRequired[int]
