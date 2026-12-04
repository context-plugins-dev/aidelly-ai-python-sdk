from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_posts_api import DataAidellyPublicPostsApi, DataAidellyPublicPostsApiDict


class PostEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataAidellyPublicPostsApi] = UNSET


class PostEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataAidellyPublicPostsApiDict]
