from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspaceLimits(SdkBaseModel):
    """Usage limits for a workspace"""

    posts_per_day: Optional[int] = UNSET
    media_per_post: Optional[int] = UNSET
    storage_gb: Optional[float] = UNSET


class WorkspaceLimitsDict(TypedDict):
    posts_per_day: NotRequired[int]
    media_per_post: NotRequired[int]
    storage_gb: NotRequired[float]
