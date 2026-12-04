from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.approval_status import ApprovalStatusOrStr
from .enums.platform import PlatformOrStr
from .enums.post_status import PostStatusOrStr


class PublicPost(SdkBaseModel):
    id: Optional[UUID] = UNSET
    platform: Optional[PlatformOrStr] = UNSET
    """Supported platform identifier. ``twitter`` and ``x`` map to the same surface; responses always normalize to
    ``twitter``. ``google_business`` posts target a single Google Business Profile location identified by
    ``platform_specific.locationName``. ``mastodon`` accounts are per-instance — the connected account carries its own
    ``instance_url``."""

    account_id: OptionalNullable[str] = UNSET
    status: Optional[PostStatusOrStr] = UNSET
    scheduled_at: Optional[RFC3339DateTime] = UNSET
    timezone: Optional[str] = UNSET
    provider_post_id: OptionalNullable[str] = UNSET
    error_code: OptionalNullable[str] = UNSET
    error: OptionalNullable[str] = UNSET
    approval_status: OptionalNullable[ApprovalStatusOrStr] = UNSET
    """Set when Team Approvals holds or records a decision on the post."""

    submitted_by_user_id: OptionalNullable[UUID] = UNSET
    submitted_for_approval_at: OptionalNullable[RFC3339DateTime] = UNSET
    rejection_reason: OptionalNullable[str] = UNSET
    """The reviewer's reason when the post was rejected or sent back for changes. When the API key's user has the client
    role in the post's workspace, a reason written by a team reviewer (owner, admin or member) is returned as null; a
    reason from a client reviewer or a client review link is always returned."""

    content: Optional[dict[str, Any]] = UNSET
    metadata: Optional[dict[str, Any]] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET
    updated_at: Optional[RFC3339DateTime] = UNSET


class PublicPostDict(TypedDict):
    id: NotRequired[UUID]
    platform: NotRequired[PlatformOrStr]
    account_id: NotRequired[str | None]
    status: NotRequired[PostStatusOrStr]
    scheduled_at: NotRequired[RFC3339DateTime]
    timezone: NotRequired[str]
    provider_post_id: NotRequired[str | None]
    error_code: NotRequired[str | None]
    error: NotRequired[str | None]
    approval_status: NotRequired[ApprovalStatusOrStr | None]
    submitted_by_user_id: NotRequired[UUID | None]
    submitted_for_approval_at: NotRequired[RFC3339DateTime | None]
    rejection_reason: NotRequired[str | None]
    content: NotRequired[dict[str, Any]]
    metadata: NotRequired[dict[str, Any]]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
