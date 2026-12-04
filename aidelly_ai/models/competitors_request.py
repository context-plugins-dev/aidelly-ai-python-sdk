from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompetitorsRequest(SdkBaseModel):
    domain: str
    display_name: Optional[str] = UNSET


class CompetitorsRequestDict(TypedDict):
    domain: str
    display_name: NotRequired[str]
