from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecommerce_store_delete_response import EcommerceStoreDeleteResponse, EcommerceStoreDeleteResponseDict


class EcommerceStoresResponseDisconnectEcommerceStore(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[EcommerceStoreDeleteResponse] = UNSET


class EcommerceStoresResponseDisconnectEcommerceStoreDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[EcommerceStoreDeleteResponseDict]
