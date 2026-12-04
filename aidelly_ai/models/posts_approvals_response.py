from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_post_approvals_api import (
    DataAidellyPublicPostApprovalsApi,
    DataAidellyPublicPostApprovalsApiDict,
)


class PostsApprovalsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicPostApprovalsApi] = UNSET
    request_id: Optional[str] = UNSET


class PostsApprovalsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicPostApprovalsApiDict]
    request_id: NotRequired[str]
