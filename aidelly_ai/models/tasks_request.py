from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.priority_tasks_request import PriorityTasksRequestOrStr
from .enums.status_tasks_request import StatusTasksRequestOrStr


class TasksRequest(SdkBaseModel):
    title: str
    """Task title."""

    description: OptionalNullable[str] = UNSET
    """Task description."""

    status: Optional[StatusTasksRequestOrStr] = UNSET
    """Task status (default "todo")."""

    priority: Optional[PriorityTasksRequestOrStr] = UNSET
    """Task priority (default "normal")."""

    assignee_user_id: OptionalNullable[UUID] = UNSET
    """UUID of assignee (must be an active workspace member)."""

    due_at: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO 8601 due date/time."""

    linked_post_id: OptionalNullable[UUID] = UNSET
    """UUID of linked post (mutually exclusive with linked_idea_id)."""

    linked_idea_id: OptionalNullable[UUID] = UNSET
    """UUID of linked idea (mutually exclusive with linked_post_id)."""


class TasksRequestDict(TypedDict):
    title: str
    description: NotRequired[str | None]
    status: NotRequired[StatusTasksRequestOrStr]
    priority: NotRequired[PriorityTasksRequestOrStr]
    assignee_user_id: NotRequired[UUID | None]
    due_at: NotRequired[RFC3339DateTime | None]
    linked_post_id: NotRequired[UUID | None]
    linked_idea_id: NotRequired[UUID | None]
