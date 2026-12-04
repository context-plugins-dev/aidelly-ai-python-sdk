from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue_data import QueueData, QueueDataDict


class DataQueuesResponse(SdkBaseModel):
    queue: Optional[QueueData] = UNSET


class DataQueuesResponseDict(TypedDict):
    queue: NotRequired[QueueDataDict]
