from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.ecommerce_provider import EcommerceProviderOrStr


class EcommerceProduct(SdkBaseModel):
    id: UUID
    store_id: UUID
    provider: EcommerceProviderOrStr
    external_id: Optional[str] = UNSET
    title: str
    description: OptionalNullable[str] = UNSET
    primary_image_url: OptionalNullable[str] = UNSET
    product_url: str
    price: OptionalNullable[str] = UNSET
    """Decimal as string."""

    currency: OptionalNullable[str] = UNSET
    """ISO-4217."""

    sku: OptionalNullable[str] = UNSET
    updated_at: Optional[RFC3339DateTime] = UNSET


class EcommerceProductDict(TypedDict):
    id: UUID
    store_id: UUID
    provider: EcommerceProviderOrStr
    external_id: NotRequired[str]
    title: str
    description: NotRequired[str | None]
    primary_image_url: NotRequired[str | None]
    product_url: str
    price: NotRequired[str | None]
    currency: NotRequired[str | None]
    sku: NotRequired[str | None]
    updated_at: NotRequired[RFC3339DateTime]
