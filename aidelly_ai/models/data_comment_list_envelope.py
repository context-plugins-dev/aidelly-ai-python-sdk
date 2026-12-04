from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .comment import Comment, CommentDict


class DataCommentListEnvelope(SdkBaseModel):
    comments: Optional[list[Comment]] = UNSET
    next_cursor: OptionalNullable[str] = UNSET
    """Cursor for fetching next page (null if at end)"""

    has_more: Optional[bool] = UNSET
    """Whether more results are available"""


class DataCommentListEnvelopeDict(TypedDict):
    comments: NotRequired[list[CommentDict]]
    next_cursor: NotRequired[str | None]
    has_more: NotRequired[bool]
