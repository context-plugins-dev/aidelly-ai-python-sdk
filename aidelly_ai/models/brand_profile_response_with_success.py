from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .brand_profile_response import BrandProfileResponse, BrandProfileResponseDict


class BrandProfileResponseWithSuccess(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[BrandProfileResponse] = UNSET


class BrandProfileResponseWithSuccessDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[BrandProfileResponseDict]
