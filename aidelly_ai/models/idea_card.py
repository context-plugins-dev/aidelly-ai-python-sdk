from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.idea_origin import IdeaOriginOrStr
from .enums.idea_status import IdeaStatusOrStr


class IdeaCard(SdkBaseModel):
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
    entry_count: int
    """Total entries (text + audio) on this idea."""

    preview: str
    """First ~280 chars of the most recent entry, for the card body."""

    has_audio: bool
    """True when at least one entry is an audio note."""

    polish_count: int
    """Number of polished outputs the idea has produced."""


class IdeaCardDict(TypedDict):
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
    entry_count: int
    preview: str
    has_audio: bool
    polish_count: int
