from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PostsCommentsRequestUpdatePostComment(SdkBaseModel):
    text: str
    """Updated comment text"""


class PostsCommentsRequestUpdatePostCommentDict(TypedDict):
    text: str
