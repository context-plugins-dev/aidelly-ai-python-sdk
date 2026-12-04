from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksRequest(SdkBaseModel):
    target_url: str
    source_platform: Optional[str] = UNSET
    """Optional originating platform identifier (e.g. ``instagram``)."""


class LinksRequestDict(TypedDict):
    target_url: str
    source_platform: NotRequired[str]
