from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item import Item, ItemDict


class QueuesItemsRequest(SdkBaseModel):
    items: list[Item]


class QueuesItemsRequestDict(TypedDict):
    items: list[ItemDict]
