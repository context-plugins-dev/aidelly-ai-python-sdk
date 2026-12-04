from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class PostsCommentsRequest(SdkBaseModel):
    text: str
    """Comment body text (@mentions are parsed automatically)"""

    parent_comment_id: OptionalNullable[UUID] = UNSET
    """ID of parent comment for threaded replies"""


class PostsCommentsRequestDict(TypedDict):
    text: str
    parent_comment_id: NotRequired[UUID | None]
