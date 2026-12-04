from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .recycle_entry import RecycleEntry, RecycleEntryDict


class CreateScheduledPostRequest(SdkBaseModel):
    platform: str
    account_id: Optional[str] = UNSET
    """A provider account ID from ``/accounts``, or a social connection UUID selector."""

    scheduled_at: RFC3339DateTime
    timezone: str = "UTC"
    payload: dict[str, Any]
    """Post content. ``payload.media`` accepts URL objects, objects with ``media_id``, or bare media-library UUID
    strings owned by the selected workspace. ``media[].type`` accepts ``image``, ``video``, ``gif``, or ``document``,
    and is resolved from the media-library row when omitted (``application/pdf`` → ``document``). LinkedIn document
    posts attach one PDF (≤100 MB, ≤300 pages) as ``media[].type = "document"``; documents on any other platform are
    rejected with ``422``."""

    recycle: Optional[list[RecycleEntry]] = UNSET
    content_campaign_id: OptionalNullable[UUID] = UNSET


class CreateScheduledPostRequestDict(TypedDict):
    platform: str
    account_id: NotRequired[str]
    scheduled_at: RFC3339DateTime
    timezone: NotRequired[str]
    payload: dict[str, Any]
    recycle: NotRequired[list[RecycleEntryDict]]
    content_campaign_id: NotRequired[UUID | None]
