from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcommerceStoreDeleteResponse(SdkBaseModel):
    id: Optional[UUID] = UNSET


class EcommerceStoreDeleteResponseDict(TypedDict):
    id: NotRequired[UUID]
