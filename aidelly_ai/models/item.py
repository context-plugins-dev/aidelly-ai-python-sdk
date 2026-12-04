from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_type_aidelly_public_queues_api import ContentTypeAidellyPublicQueuesApiOrStr


class Item(SdkBaseModel):
    content_type: ContentTypeAidellyPublicQueuesApiOrStr = Field(alias="contentType")
    """Type of content being queued"""

    content_id: str = Field(alias="contentId")
    """ID of the content item"""

    caption_override: Optional[str] = Field(default=UNSET, alias="captionOverride")
    """Optional custom caption to override content default"""


class ItemDict(TypedDict):
    content_type: ContentTypeAidellyPublicQueuesApiOrStr
    content_id: str
    caption_override: NotRequired[str]
