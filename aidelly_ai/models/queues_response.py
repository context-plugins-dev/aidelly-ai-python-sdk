from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_queues_api import DataAidellyPublicQueuesApi, DataAidellyPublicQueuesApiDict


class QueuesResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicQueuesApi] = UNSET
    request_id: Optional[str] = UNSET


class QueuesResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicQueuesApiDict]
    request_id: NotRequired[str]
