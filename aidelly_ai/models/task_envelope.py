from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_tasks_api import DataAidellyPublicTasksApi, DataAidellyPublicTasksApiDict


class TaskEnvelope(SdkBaseModel):
    success: bool
    request_id: UUID
    data: Optional[DataAidellyPublicTasksApi] = UNSET


class TaskEnvelopeDict(TypedDict):
    success: bool
    request_id: UUID
    data: NotRequired[DataAidellyPublicTasksApiDict]
