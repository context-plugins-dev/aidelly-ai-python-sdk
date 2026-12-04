from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.draft_kind_drafts_request import DraftKindDraftsRequestOrStr


class DraftsRequest(SdkBaseModel):
    text: str
    """Draft content / caption."""

    title: OptionalNullable[str] = UNSET
    """Draft title (optional)."""

    platform: Optional[str] = UNSET
    """Primary platform (e.g., "twitter", "instagram"). Provide ``platform`` or a non-empty ``platforms`` array — one of
    the two is required."""

    platforms: Optional[list[str]] = UNSET
    """List of platforms (optional, normalizes "x" to "twitter")."""

    media_urls: Optional[list[str]] = UNSET
    """Media URLs (optional)."""

    draft_kind: Optional[DraftKindDraftsRequestOrStr] = UNSET
    """Draft composition type (default "post")."""

    draft_planned_for: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO 8601 date/time for calendar placement (optional, does not schedule)."""


class DraftsRequestDict(TypedDict):
    text: str
    title: NotRequired[str | None]
    platform: NotRequired[str]
    platforms: NotRequired[list[str]]
    media_urls: NotRequired[list[str]]
    draft_kind: NotRequired[DraftKindDraftsRequestOrStr]
    draft_planned_for: NotRequired[RFC3339DateTime | None]
