from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecommerce_store import EcommerceStore, EcommerceStoreDict


class EcommerceStoresResponseWithDataAsEcommerceStore(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[EcommerceStore] = UNSET
    request_id: Optional[str] = UNSET


class EcommerceStoresResponseWithDataAsEcommerceStoreDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[EcommerceStoreDict]
    request_id: NotRequired[str]
