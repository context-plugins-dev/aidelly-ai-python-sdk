from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_queues_response import DataQueuesResponse, DataQueuesResponseDict


class QueuesResponseCreateQueue(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataQueuesResponse] = UNSET
    request_id: Optional[str] = UNSET


class QueuesResponseCreateQueueDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataQueuesResponseDict]
    request_id: NotRequired[str]
