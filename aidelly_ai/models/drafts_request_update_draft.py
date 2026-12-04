from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.draft_kind_drafts_request_update_draft import DraftKindDraftsRequestUpdateDraftOrStr


class DraftsRequestUpdateDraft(SdkBaseModel):
    text: Optional[str] = UNSET
    """Draft content / caption."""

    title: OptionalNullable[str] = UNSET
    """Draft title."""

    media_urls: Optional[list[str]] = UNSET
    """Media URLs."""

    draft_kind: Optional[DraftKindDraftsRequestUpdateDraftOrStr] = UNSET
    """Draft composition type."""

    draft_planned_for: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO 8601 date/time for calendar placement (null clears it)."""


class DraftsRequestUpdateDraftDict(TypedDict):
    text: NotRequired[str]
    title: NotRequired[str | None]
    media_urls: NotRequired[list[str]]
    draft_kind: NotRequired[DraftKindDraftsRequestUpdateDraftOrStr]
    draft_planned_for: NotRequired[RFC3339DateTime | None]
