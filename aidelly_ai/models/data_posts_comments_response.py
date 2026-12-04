from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataPostsCommentsResponse(SdkBaseModel):
    id: Optional[UUID] = UNSET


class DataPostsCommentsResponseDict(TypedDict):
    id: NotRequired[UUID]
