from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aidelly_public_scheduled_posts_api import StatusAidellyPublicScheduledPostsApiOrStr


class ScheduledPostDeleteResponse(SdkBaseModel):
    id: Optional[UUID] = UNSET
    status: Optional[StatusAidellyPublicScheduledPostsApiOrStr] = UNSET


class ScheduledPostDeleteResponseDict(TypedDict):
    id: NotRequired[UUID]
    status: NotRequired[StatusAidellyPublicScheduledPostsApiOrStr]
