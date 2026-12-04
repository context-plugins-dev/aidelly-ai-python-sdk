from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pagination_aidelly_public_tasks_api import PaginationAidellyPublicTasksApi, PaginationAidellyPublicTasksApiDict
from .task import Task, TaskDict


class DataTaskListEnvelope(SdkBaseModel):
    tasks: Optional[list[Task]] = UNSET
    pagination: Optional[PaginationAidellyPublicTasksApi] = UNSET


class DataTaskListEnvelopeDict(TypedDict):
    tasks: NotRequired[list[TaskDict]]
    pagination: NotRequired[PaginationAidellyPublicTasksApiDict]
