from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_ecommerce_api import DataAidellyPublicEcommerceApi, DataAidellyPublicEcommerceApiDict


class EcommerceStoresResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicEcommerceApi] = UNSET
    request_id: Optional[str] = UNSET


class EcommerceStoresResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicEcommerceApiDict]
    request_id: NotRequired[str]
