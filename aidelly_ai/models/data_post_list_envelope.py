from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .public_post import PublicPost, PublicPostDict


class DataPostListEnvelope(SdkBaseModel):
    items: Optional[list[PublicPost]] = UNSET
    count: Optional[int] = UNSET
    """Number of items on this page."""

    has_more: Optional[bool] = UNSET
    """True when further pages are available."""

    next_cursor: OptionalNullable[str] = UNSET
    """Pass as ``cursor`` to fetch the next page. Null on the last page."""


class DataPostListEnvelopeDict(TypedDict):
    items: NotRequired[list[PublicPostDict]]
    count: NotRequired[int]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
