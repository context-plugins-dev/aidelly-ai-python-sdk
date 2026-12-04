from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.idea_origin import IdeaOriginOrStr
from .enums.idea_status import IdeaStatusOrStr


class Idea(SdkBaseModel):
    id: UUID
    workspace_id: UUID
    created_by_user_id: OptionalNullable[UUID] = UNSET
    title: str | None
    tags: list[str]
    pinned: bool
    status: IdeaStatusOrStr
    origin: IdeaOriginOrStr
    """How the idea was started."""

    seed_topic: OptionalNullable[str] = UNSET
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    last_activity_at: RFC3339DateTime
    archived_at: OptionalNullable[RFC3339DateTime] = UNSET


class IdeaDict(TypedDict):
    id: UUID
    workspace_id: UUID
    created_by_user_id: NotRequired[UUID | None]
    title: str | None
    tags: list[str]
    pinned: bool
    status: IdeaStatusOrStr
    origin: IdeaOriginOrStr
    seed_topic: NotRequired[str | None]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    last_activity_at: RFC3339DateTime
    archived_at: NotRequired[RFC3339DateTime | None]
