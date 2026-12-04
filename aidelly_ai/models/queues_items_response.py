from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_queues_items_response import DataQueuesItemsResponse, DataQueuesItemsResponseDict


class QueuesItemsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataQueuesItemsResponse] = UNSET
    request_id: Optional[str] = UNSET


class QueuesItemsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataQueuesItemsResponseDict]
    request_id: NotRequired[str]
