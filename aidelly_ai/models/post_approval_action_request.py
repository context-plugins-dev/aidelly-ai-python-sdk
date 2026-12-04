from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_aidelly_public_post_approvals_api import ActionAidellyPublicPostApprovalsApiOrStr


class PostApprovalActionRequest(SdkBaseModel):
    action: ActionAidellyPublicPostApprovalsApiOrStr
    post_id: Optional[UUID] = UNSET
    """Required when actioning a single post."""

    post_ids: Optional[list[UUID]] = UNSET
    """Required when bulk-actioning multiple posts."""

    comment: Optional[str] = UNSET
    """Optional. Stored as the rejection reason on ``reject``."""


class PostApprovalActionRequestDict(TypedDict):
    action: ActionAidellyPublicPostApprovalsApiOrStr
    post_id: NotRequired[UUID]
    post_ids: NotRequired[list[UUID]]
    comment: NotRequired[str]
