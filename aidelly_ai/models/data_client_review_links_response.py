from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .link_data import LinkData, LinkDataDict


class DataClientReviewLinksResponse(SdkBaseModel):
    link: Optional[LinkData] = UNSET
    token: Optional[str] = UNSET
    """Raw portal token, returned exactly once"""

    portal_url: Optional[str] = UNSET
    """Full portal URL that clients navigate to"""


class DataClientReviewLinksResponseDict(TypedDict):
    link: NotRequired[LinkDataDict]
    token: NotRequired[str]
    portal_url: NotRequired[str]
