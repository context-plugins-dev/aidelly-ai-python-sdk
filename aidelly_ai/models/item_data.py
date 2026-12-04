from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class ItemData(SdkBaseModel):
    id: Optional[UUID] = UNSET
    queue_id: Optional[UUID] = Field(default=UNSET, alias="queueId")
    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    content_id: Optional[str] = Field(default=UNSET, alias="contentId")
    caption_override: OptionalNullable[str] = Field(default=UNSET, alias="captionOverride")
    position: Optional[int] = UNSET
    """Position in queue tail"""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")


class ItemDataDict(TypedDict):
    id: NotRequired[UUID]
    queue_id: NotRequired[UUID]
    content_type: NotRequired[str]
    content_id: NotRequired[str]
    caption_override: NotRequired[str | None]
    position: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
