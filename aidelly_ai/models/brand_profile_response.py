from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrandProfileResponse(SdkBaseModel):
    brand_profile: Optional[dict[str, Any]] = UNSET


class BrandProfileResponseDict(TypedDict):
    brand_profile: NotRequired[dict[str, Any]]
