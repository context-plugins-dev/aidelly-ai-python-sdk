from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.ecommerce_provider import EcommerceProviderOrStr
from .enums.status_aidelly_public_ecommerce_api import StatusAidellyPublicEcommerceApiOrStr


class EcommerceStore(SdkBaseModel):
    id: UUID
    provider: EcommerceProviderOrStr
    shop_domain: str
    status: StatusAidellyPublicEcommerceApiOrStr
    product_count: Optional[int] = UNSET
    last_synced_at: OptionalNullable[RFC3339DateTime] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET


class EcommerceStoreDict(TypedDict):
    id: UUID
    provider: EcommerceProviderOrStr
    shop_domain: str
    status: StatusAidellyPublicEcommerceApiOrStr
    product_count: NotRequired[int]
    last_synced_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
