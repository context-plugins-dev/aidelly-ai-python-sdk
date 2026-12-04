from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery import Delivery, DeliveryDict
from .enums.mode import ModeOrStr
from .public_post import PublicPost, PublicPostDict


class DataAidellyPublicPostsApi(SdkBaseModel):
    mode: Optional[ModeOrStr] = UNSET
    requires_approval: Optional[bool] = UNSET
    delivery: Optional[Delivery] = UNSET
    post: Optional[PublicPost] = UNSET


class DataAidellyPublicPostsApiDict(TypedDict):
    mode: NotRequired[ModeOrStr]
    requires_approval: NotRequired[bool]
    delivery: NotRequired[DeliveryDict]
    post: NotRequired[PublicPostDict]
