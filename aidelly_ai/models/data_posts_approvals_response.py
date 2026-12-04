from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataPostsApprovalsResponse(SdkBaseModel):
    actioned_count: Optional[int] = UNSET


class DataPostsApprovalsResponseDict(TypedDict):
    actioned_count: NotRequired[int]
