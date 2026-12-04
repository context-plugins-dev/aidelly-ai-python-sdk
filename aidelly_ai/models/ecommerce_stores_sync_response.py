from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_ecommerce_stores_sync_response import DataEcommerceStoresSyncResponse, DataEcommerceStoresSyncResponseDict


class EcommerceStoresSyncResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataEcommerceStoresSyncResponse] = UNSET
    request_id: Optional[str] = UNSET


class EcommerceStoresSyncResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataEcommerceStoresSyncResponseDict]
    request_id: NotRequired[str]
