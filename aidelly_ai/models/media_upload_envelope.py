from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_media_upload_envelope import DataMediaUploadEnvelope, DataMediaUploadEnvelopeDict


class MediaUploadEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataMediaUploadEnvelope] = UNSET


class MediaUploadEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataMediaUploadEnvelopeDict]
