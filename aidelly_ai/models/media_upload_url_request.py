from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MediaUploadUrlRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    file_name: str
    content_type: str
    file_size: int
    """Maximum 2 GB."""

    folder: Optional[str] = UNSET


class MediaUploadUrlRequestDict(TypedDict):
    file_name: str
    content_type: str
    file_size: int
    folder: NotRequired[str]
