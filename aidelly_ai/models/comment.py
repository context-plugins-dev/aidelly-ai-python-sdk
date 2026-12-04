from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .author import Author, AuthorDict
from .mention import Mention, MentionDict


class Comment(SdkBaseModel):
    id: UUID
    """Comment ID"""

    post_id: UUID
    """ID of the post this comment is on"""

    parent_comment_id: OptionalNullable[UUID] = UNSET
    """ID of parent comment (for threaded replies)"""

    body: str
    """Comment text content"""

    author: Author
    mentions: list[Mention]
    """List of @mentioned users (parsed from body)"""

    created_at: RFC3339DateTime
    """Comment creation timestamp"""

    updated_at: RFC3339DateTime
    """Comment last update timestamp"""

    edited_at: OptionalNullable[RFC3339DateTime] = UNSET
    """When comment text was last edited (null if never edited)"""


class CommentDict(TypedDict):
    id: UUID
    post_id: UUID
    parent_comment_id: NotRequired[UUID | None]
    body: str
    author: AuthorDict
    mentions: list[MentionDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    edited_at: NotRequired[RFC3339DateTime | None]
