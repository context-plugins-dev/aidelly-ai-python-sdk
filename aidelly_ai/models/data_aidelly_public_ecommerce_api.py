from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecommerce_store import EcommerceStore, EcommerceStoreDict


class DataAidellyPublicEcommerceApi(SdkBaseModel):
    stores: Optional[list[EcommerceStore]] = UNSET


class DataAidellyPublicEcommerceApiDict(TypedDict):
    stores: NotRequired[list[EcommerceStoreDict]]
