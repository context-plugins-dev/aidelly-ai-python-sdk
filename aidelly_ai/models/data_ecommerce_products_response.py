from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .ecommerce_product import EcommerceProduct, EcommerceProductDict


class DataEcommerceProductsResponse(SdkBaseModel):
    products: Optional[list[EcommerceProduct]] = UNSET
    has_more: Optional[bool] = UNSET
    """Whether another page exists after this one."""

    next_cursor: OptionalNullable[str] = UNSET
    """Opaque cursor for the next page; null on the last page."""


class DataEcommerceProductsResponseDict(TypedDict):
    products: NotRequired[list[EcommerceProductDict]]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
