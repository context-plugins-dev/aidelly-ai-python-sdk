from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_photos_api import DataAidellyPublicPhotosApi, DataAidellyPublicPhotosApiDict


class CreatePhotoResponse(SdkBaseModel):
    success: bool
    request_id: UUID
    data: Optional[DataAidellyPublicPhotosApi] = UNSET


class CreatePhotoResponseDict(TypedDict):
    success: bool
    request_id: UUID
    data: NotRequired[DataAidellyPublicPhotosApiDict]
