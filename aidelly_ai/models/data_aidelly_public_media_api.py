from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAidellyPublicMediaApi(SdkBaseModel):
    media_id: Optional[UUID] = UNSET
    bucket: Optional[str] = UNSET
    storage_path: Optional[str] = UNSET
    read_url: Optional[str] = UNSET
    """Stable readable URL to use in ``content.media[].url`` when creating posts."""

    content_type: Optional[str] = UNSET
    file_size: Optional[int] = UNSET


class DataAidellyPublicMediaApiDict(TypedDict):
    media_id: NotRequired[UUID]
    bucket: NotRequired[str]
    storage_path: NotRequired[str]
    read_url: NotRequired[str]
    content_type: NotRequired[str]
    file_size: NotRequired[int]
