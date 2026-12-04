from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upload import Upload, UploadDict


class DataMediaUploadEnvelope(SdkBaseModel):
    media_id: Optional[UUID] = UNSET
    bucket: Optional[str] = UNSET
    storage_path: Optional[str] = UNSET
    read_url: Optional[str] = UNSET
    """Stable readable URL to use in ``content.media[].url`` when creating posts."""

    upload: Optional[Upload] = UNSET


class DataMediaUploadEnvelopeDict(TypedDict):
    media_id: NotRequired[UUID]
    bucket: NotRequired[str]
    storage_path: NotRequired[str]
    read_url: NotRequired[str]
    upload: NotRequired[UploadDict]
