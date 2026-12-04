from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_task_list_envelope import DataTaskListEnvelope, DataTaskListEnvelopeDict


class TaskListEnvelope(SdkBaseModel):
    success: bool
    request_id: UUID
    data: Optional[DataTaskListEnvelope] = UNSET


class TaskListEnvelopeDict(TypedDict):
    success: bool
    request_id: UUID
    data: NotRequired[DataTaskListEnvelopeDict]
