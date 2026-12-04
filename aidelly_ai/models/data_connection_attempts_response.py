from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .attempt import Attempt, AttemptDict


class DataConnectionAttemptsResponse(SdkBaseModel):
    attempts: Optional[list[Attempt]] = UNSET
    count: Optional[int] = UNSET
    has_more: Optional[bool] = UNSET
    """Whether another page exists after this one."""

    next_cursor: OptionalNullable[str] = UNSET
    """Opaque cursor for the next page; null on the last page."""


class DataConnectionAttemptsResponseDict(TypedDict):
    attempts: NotRequired[list[AttemptDict]]
    count: NotRequired[int]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
