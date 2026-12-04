from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.platform_aidelly_public_creators_api import PlatformAidellyPublicCreatorsApiOrStr


class CreatorsRequest(SdkBaseModel):
    handle: str
    platform: PlatformAidellyPublicCreatorsApiOrStr
    display_name: Optional[str] = UNSET


class CreatorsRequestDict(TypedDict):
    handle: str
    platform: PlatformAidellyPublicCreatorsApiOrStr
    display_name: NotRequired[str]
