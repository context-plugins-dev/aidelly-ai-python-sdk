from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_ecommerce_products_response import DataEcommerceProductsResponse, DataEcommerceProductsResponseDict


class EcommerceProductsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataEcommerceProductsResponse] = UNSET
    request_id: Optional[str] = UNSET


class EcommerceProductsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataEcommerceProductsResponseDict]
    request_id: NotRequired[str]
