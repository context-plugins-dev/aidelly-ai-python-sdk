from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.content_type import ContentTypeOrStr


class BrainDocumentsUploadUrlRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    file_name: str
    content_type: ContentTypeOrStr
    file_size: int
    """File size in bytes (10 MB max)."""


class BrainDocumentsUploadUrlRequestDict(TypedDict):
    file_name: str
    content_type: ContentTypeOrStr
    file_size: int
