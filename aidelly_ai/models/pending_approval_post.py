from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.scheduled_post_approval_status import ScheduledPostApprovalStatusOrStr


class PendingApprovalPost(SdkBaseModel):
    id: UUID
    platform: str
    account_id: OptionalNullable[str] = UNSET
    scheduled_at: RFC3339DateTime
    timezone: Optional[str] = UNSET
    approval_status: ScheduledPostApprovalStatusOrStr
    submitted_by_user_id: OptionalNullable[UUID] = UNSET
    submitted_for_approval_at: OptionalNullable[RFC3339DateTime] = UNSET
    rejection_reason: OptionalNullable[str] = UNSET
    payload: Optional[dict[str, Any]] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET


class PendingApprovalPostDict(TypedDict):
    id: UUID
    platform: str
    account_id: NotRequired[str | None]
    scheduled_at: RFC3339DateTime
    timezone: NotRequired[str]
    approval_status: ScheduledPostApprovalStatusOrStr
    submitted_by_user_id: NotRequired[UUID | None]
    submitted_for_approval_at: NotRequired[RFC3339DateTime | None]
    rejection_reason: NotRequired[str | None]
    payload: NotRequired[dict[str, Any]]
    created_at: NotRequired[RFC3339DateTime]
