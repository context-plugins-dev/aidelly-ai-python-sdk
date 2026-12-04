from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaginationAidellyPublicDraftsApi(SdkBaseModel):
    offset: Optional[int] = UNSET
    limit: Optional[int] = UNSET
    has_next: Optional[bool] = UNSET


class PaginationAidellyPublicDraftsApiDict(TypedDict):
    offset: NotRequired[int]
    limit: NotRequired[int]
    has_next: NotRequired[bool]
