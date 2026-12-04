from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAidellyPublicCampaignsApi(SdkBaseModel):
    deleted: Optional[bool] = UNSET
    campaign_id: Optional[UUID] = UNSET
    soft_deleted: Optional[bool] = UNSET
    """True when publish history forced a soft delete."""

    referencing_scheduled_posts: Optional[int] = UNSET
    """Scheduled/published posts that referenced the campaign."""


class DataAidellyPublicCampaignsApiDict(TypedDict):
    deleted: NotRequired[bool]
    campaign_id: NotRequired[UUID]
    soft_deleted: NotRequired[bool]
    referencing_scheduled_posts: NotRequired[int]
