from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .credits import Credits, CreditsDict
from .failed_item import FailedItem, FailedItemDict
from .next_scheduled_post import NextScheduledPost, NextScheduledPostDict
from .queue_item import QueueItem, QueueItemDict


class WorkspaceData(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    slug: Optional[str] = UNSET
    logo_url: OptionalNullable[str] = Field(default=UNSET, alias="logoUrl")
    todays_queue_count: Optional[int] = Field(default=UNSET, alias="todaysQueueCount")
    failed_recent_count: Optional[int] = Field(default=UNSET, alias="failedRecentCount")
    """Failed posts in the last 24 hours."""

    approvals_content_pending: Optional[int] = Field(default=UNSET, alias="approvalsContentPending")
    approvals_team_pending: Optional[int] = Field(default=UNSET, alias="approvalsTeamPending")
    credits_used_mtd: Optional[int] = Field(default=UNSET, alias="creditsUsedMtd")
    queue_items: Optional[list[QueueItem]] = Field(default=UNSET, alias="queueItems")
    """Up to 5 of today's scheduled posts."""

    next_scheduled_post: OptionalNullable[NextScheduledPost] = Field(default=UNSET, alias="nextScheduledPost")
    """The next upcoming scheduled post (not bounded to today)."""

    failed_items: Optional[list[FailedItem]] = Field(default=UNSET, alias="failedItems")
    """Failed posts from the last 24 hours."""

    inbox_pending_count: Optional[int] = Field(default=UNSET, alias="inboxPendingCount")
    inbox_comments_count: Optional[int] = Field(default=UNSET, alias="inboxCommentsCount")
    inbox_dms_count: Optional[int] = Field(default=UNSET, alias="inboxDmsCount")
    inbox_cap_exceeded: Optional[bool] = Field(default=UNSET, alias="inboxCapExceeded")
    credits: Optional[Credits] = UNSET


class WorkspaceDataDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    slug: NotRequired[str]
    logo_url: NotRequired[str | None]
    todays_queue_count: NotRequired[int]
    failed_recent_count: NotRequired[int]
    approvals_content_pending: NotRequired[int]
    approvals_team_pending: NotRequired[int]
    credits_used_mtd: NotRequired[int]
    queue_items: NotRequired[list[QueueItemDict]]
    next_scheduled_post: NotRequired[NextScheduledPostDict | None]
    failed_items: NotRequired[list[FailedItemDict]]
    inbox_pending_count: NotRequired[int]
    inbox_comments_count: NotRequired[int]
    inbox_dms_count: NotRequired[int]
    inbox_cap_exceeded: NotRequired[bool]
    credits: NotRequired[CreditsDict]
