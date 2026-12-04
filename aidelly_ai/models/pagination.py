from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Pagination(SdkBaseModel):
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    total: Optional[int] = UNSET
    has_next: Optional[bool] = Field(default=UNSET, alias="hasNext")
    has_prev: Optional[bool] = Field(default=UNSET, alias="hasPrev")


class PaginationDict(TypedDict):
    limit: NotRequired[int]
    offset: NotRequired[int]
    total: NotRequired[int]
    has_next: NotRequired[bool]
    has_prev: NotRequired[bool]
