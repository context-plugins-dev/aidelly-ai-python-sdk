from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.actor_type import ActorTypeOrStr


class ActivityEvent(SdkBaseModel):
    id: int
    """Event ID."""

    action: str
    """Action that occurred (e.g., "post_created", "member_added")."""

    actor_type: ActorTypeOrStr
    """Type of actor that performed the action."""

    actor_id: UUID | None
    """ID of the actor (user UUID if actor_type is "user", null otherwise)."""

    target_type: OptionalNullable[str] = UNSET
    """Type of entity targeted by the action (e.g., "post", "member")."""

    target_id: OptionalNullable[str] = UNSET
    """ID of the entity targeted by the action."""

    created_at: RFC3339DateTime
    """ISO 8601 timestamp when the action occurred."""


class ActivityEventDict(TypedDict):
    id: int
    action: str
    actor_type: ActorTypeOrStr
    actor_id: UUID | None
    target_type: NotRequired[str | None]
    target_id: NotRequired[str | None]
    created_at: RFC3339DateTime
