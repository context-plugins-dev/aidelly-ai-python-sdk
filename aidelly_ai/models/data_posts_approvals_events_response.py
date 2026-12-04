from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .post_approval_event import PostApprovalEvent, PostApprovalEventDict


class DataPostsApprovalsEventsResponse(SdkBaseModel):
    events: Optional[list[PostApprovalEvent]] = UNSET


class DataPostsApprovalsEventsResponseDict(TypedDict):
    events: NotRequired[list[PostApprovalEventDict]]
