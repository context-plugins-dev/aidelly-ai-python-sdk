from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_tasks_response import DataTasksResponse, DataTasksResponseDict


class TasksResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    request_id: Optional[str] = UNSET
    data: Optional[DataTasksResponse] = UNSET


class TasksResponseDict(TypedDict):
    success: NotRequired[bool]
    request_id: NotRequired[str]
    data: NotRequired[DataTasksResponseDict]
