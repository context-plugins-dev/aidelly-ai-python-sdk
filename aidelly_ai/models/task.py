from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.priority import PriorityOrStr
from .enums.source_aidelly_public_tasks_api import SourceAidellyPublicTasksApiOrStr
from .enums.status_aidelly_public_tasks_api import StatusAidellyPublicTasksApiOrStr


class Task(SdkBaseModel):
    id: UUID
    title: str
    description: OptionalNullable[str] = UNSET
    status: StatusAidellyPublicTasksApiOrStr
    priority: PriorityOrStr
    assignee_user_id: OptionalNullable[UUID] = UNSET
    due_at: OptionalNullable[RFC3339DateTime] = UNSET
    linked_post_id: OptionalNullable[UUID] = UNSET
    linked_idea_id: OptionalNullable[UUID] = UNSET
    source: Optional[SourceAidellyPublicTasksApiOrStr] = UNSET
    created_by_user_id: Optional[UUID] = UNSET
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    completed_at: OptionalNullable[RFC3339DateTime] = UNSET


class TaskDict(TypedDict):
    id: UUID
    title: str
    description: NotRequired[str | None]
    status: StatusAidellyPublicTasksApiOrStr
    priority: PriorityOrStr
    assignee_user_id: NotRequired[UUID | None]
    due_at: NotRequired[RFC3339DateTime | None]
    linked_post_id: NotRequired[UUID | None]
    linked_idea_id: NotRequired[UUID | None]
    source: NotRequired[SourceAidellyPublicTasksApiOrStr]
    created_by_user_id: NotRequired[UUID]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    completed_at: NotRequired[RFC3339DateTime | None]
