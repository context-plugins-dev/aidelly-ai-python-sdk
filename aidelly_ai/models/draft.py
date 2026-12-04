from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.draft_kind import DraftKindOrStr


class Draft(SdkBaseModel):
    id: UUID
    title: OptionalNullable[str] = UNSET
    text: str
    platform: str
    platforms: list[str]
    media_urls: list[str]
    draft_kind: OptionalNullable[DraftKindOrStr] = UNSET
    draft_planned_for: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO 8601 date/time for calendar placement. Does not schedule the draft — drafts never publish."""

    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime


class DraftDict(TypedDict):
    id: UUID
    title: NotRequired[str | None]
    text: str
    platform: str
    platforms: list[str]
    media_urls: list[str]
    draft_kind: NotRequired[DraftKindOrStr | None]
    draft_planned_for: NotRequired[RFC3339DateTime | None]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
