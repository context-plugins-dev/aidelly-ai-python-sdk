from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.event_type import EventTypeOrStr


class PostApprovalEvent(SdkBaseModel):
    id: UUID
    post_id: UUID
    actor_user_id: OptionalNullable[UUID] = UNSET
    event_type: EventTypeOrStr
    comment: OptionalNullable[str] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET
    created_at: RFC3339DateTime


class PostApprovalEventDict(TypedDict):
    id: UUID
    post_id: UUID
    actor_user_id: NotRequired[UUID | None]
    event_type: EventTypeOrStr
    comment: NotRequired[str | None]
    metadata: NotRequired[dict[str, Any]]
    created_at: RFC3339DateTime
