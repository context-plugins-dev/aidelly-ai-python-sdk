from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.scheduled_post_approval_status import ScheduledPostApprovalStatusOrStr
from .enums.status_scheduled_post import StatusScheduledPostOrStr
from .recycle_entry import RecycleEntry, RecycleEntryDict


class ScheduledPost(SdkBaseModel):
    id: UUID
    platform: str
    account_id: OptionalNullable[str] = UNSET
    scheduled_at: RFC3339DateTime
    timezone: str
    status: StatusScheduledPostOrStr
    approval_status: Optional[ScheduledPostApprovalStatusOrStr] = UNSET
    source_post_id: OptionalNullable[UUID] = UNSET
    """Set when this row is a recycle child of another post."""

    recycle: Optional[list[RecycleEntry]] = UNSET
    content_campaign_id: OptionalNullable[UUID] = UNSET
    payload: Optional[dict[str, Any]] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET


class ScheduledPostDict(TypedDict):
    id: UUID
    platform: str
    account_id: NotRequired[str | None]
    scheduled_at: RFC3339DateTime
    timezone: str
    status: StatusScheduledPostOrStr
    approval_status: NotRequired[ScheduledPostApprovalStatusOrStr]
    source_post_id: NotRequired[UUID | None]
    recycle: NotRequired[list[RecycleEntryDict]]
    content_campaign_id: NotRequired[UUID | None]
    payload: NotRequired[dict[str, Any]]
    created_at: NotRequired[RFC3339DateTime]
