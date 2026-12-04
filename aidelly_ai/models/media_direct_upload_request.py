from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MediaDirectUploadRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    file_name: str
    content_type: Optional[str] = UNSET
    """Required when using file_base64 or data_url."""

    folder: Optional[str] = UNSET
    file_base64: Optional[str] = UNSET
    """Base64-encoded file bytes."""

    data_url: Optional[str] = UNSET
    """Data URL such as data:image/png;base64,..."""

    source_url: Optional[str] = UNSET
    """Public HTTPS URL to fetch server-side."""


class MediaDirectUploadRequestDict(TypedDict):
    file_name: str
    content_type: NotRequired[str]
    folder: NotRequired[str]
    file_base64: NotRequired[str]
    data_url: NotRequired[str]
    source_url: NotRequired[str]
