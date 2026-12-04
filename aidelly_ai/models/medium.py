from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aidelly_public_posts_api import TypeAidellyPublicPostsApiOrStr


class Medium(SdkBaseModel):
    url: str
    """Publishable media URL. Use ``read_url`` returned by ``POST /media/upload-url``."""

    read_url: Optional[str] = UNSET
    """MCP-friendly alias for ``url``."""

    media_id: Optional[str] = UNSET
    """Media id returned by ``POST /media/upload-url``. Accepted when ``url``/``read_url`` is not available."""

    type_: Optional[TypeAidellyPublicPostsApiOrStr] = Field(default=UNSET, alias="type")
    """Attachment kind. Optional — resolved from the media-library row when omitted. ``document`` is LinkedIn-only."""


class MediumDict(TypedDict):
    url: str
    read_url: NotRequired[str]
    media_id: NotRequired[str]
    type_: NotRequired[TypeAidellyPublicPostsApiOrStr]
