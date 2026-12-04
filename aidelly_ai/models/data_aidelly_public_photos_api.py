from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .photo import Photo, PhotoDict


class DataAidellyPublicPhotosApi(SdkBaseModel):
    photo: Optional[Photo] = UNSET


class DataAidellyPublicPhotosApiDict(TypedDict):
    photo: NotRequired[PhotoDict]
