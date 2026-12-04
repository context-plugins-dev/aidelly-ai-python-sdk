from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_media_api import DataAidellyPublicMediaApi, DataAidellyPublicMediaApiDict


class MediaDirectUploadEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataAidellyPublicMediaApi] = UNSET


class MediaDirectUploadEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataAidellyPublicMediaApiDict]
