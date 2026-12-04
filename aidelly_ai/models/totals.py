from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Totals(SdkBaseModel):
    """Sums across all returned workspaces."""

    todays_queue_count: Optional[int] = Field(default=UNSET, alias="todaysQueueCount")
    failed_recent_count: Optional[int] = Field(default=UNSET, alias="failedRecentCount")
    """Failed posts in the last 24 hours."""

    approvals_content_pending: Optional[int] = Field(default=UNSET, alias="approvalsContentPending")
    approvals_team_pending: Optional[int] = Field(default=UNSET, alias="approvalsTeamPending")
    inbox_pending_count: Optional[int] = Field(default=UNSET, alias="inboxPendingCount")
    credits_used_mtd: Optional[int] = Field(default=UNSET, alias="creditsUsedMtd")
    """Credits burned in the current UTC calendar month."""


class TotalsDict(TypedDict):
    todays_queue_count: NotRequired[int]
    failed_recent_count: NotRequired[int]
    approvals_content_pending: NotRequired[int]
    approvals_team_pending: NotRequired[int]
    inbox_pending_count: NotRequired[int]
    credits_used_mtd: NotRequired[int]
