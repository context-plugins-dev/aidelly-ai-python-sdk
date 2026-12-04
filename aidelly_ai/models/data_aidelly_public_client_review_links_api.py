from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .link import Link, LinkDict


class DataAidellyPublicClientReviewLinksApi(SdkBaseModel):
    links: Optional[list[Link]] = UNSET


class DataAidellyPublicClientReviewLinksApiDict(TypedDict):
    links: NotRequired[list[LinkDict]]
