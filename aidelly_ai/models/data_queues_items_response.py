from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item_data import ItemData, ItemDataDict


class DataQueuesItemsResponse(SdkBaseModel):
    items: Optional[list[ItemData]] = UNSET


class DataQueuesItemsResponseDict(TypedDict):
    items: NotRequired[list[ItemDataDict]]
