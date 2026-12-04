from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recycle_entry import RecycleEntry, RecycleEntryDict


class UpdateScheduledPostRequest(SdkBaseModel):
    scheduled_at: Optional[RFC3339DateTime] = UNSET
    timezone: Optional[str] = UNSET
    payload: Optional[dict[str, Any]] = UNSET
    """Replacement post content. ``payload.media`` accepts URL objects, objects with ``media_id``, or bare media-library
    UUID strings owned by the selected workspace."""

    recycle: Optional[list[RecycleEntry]] = UNSET


class UpdateScheduledPostRequestDict(TypedDict):
    scheduled_at: NotRequired[RFC3339DateTime]
    timezone: NotRequired[str]
    payload: NotRequired[dict[str, Any]]
    recycle: NotRequired[list[RecycleEntryDict]]
