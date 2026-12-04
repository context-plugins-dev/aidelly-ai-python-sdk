from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aidelly_public_posts_api import StatusAidellyPublicPostsApiOrStr
from .error_aidelly_public_posts_api import ErrorAidellyPublicPostsApi, ErrorAidellyPublicPostsApiDict
from .public_post import PublicPost, PublicPostDict


class Result(SdkBaseModel):
    index: int
    """Zero-based position in the request ``posts`` array."""

    status: StatusAidellyPublicPostsApiOrStr
    post: Optional[PublicPost] = UNSET
    error: Optional[ErrorAidellyPublicPostsApi] = UNSET


class ResultDict(TypedDict):
    index: int
    status: StatusAidellyPublicPostsApiOrStr
    post: NotRequired[PublicPostDict]
    error: NotRequired[ErrorAidellyPublicPostsApiDict]
