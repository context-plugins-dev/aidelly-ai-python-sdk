from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status_aidelly_public_webhooks_api import StatusAidellyPublicWebhooksApiOrStr


class WebhookDelivery(SdkBaseModel):
    """A webhook delivery attempt"""

    id: Optional[UUID] = UNSET
    event: Optional[str] = UNSET
    event_id: Optional[UUID] = UNSET
    status: Optional[StatusAidellyPublicWebhooksApiOrStr] = UNSET
    attempt_count: Optional[int] = UNSET
    last_status_code: OptionalNullable[int] = UNSET
    last_error: OptionalNullable[str] = UNSET
    next_attempt_at: OptionalNullable[RFC3339DateTime] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET
    updated_at: Optional[RFC3339DateTime] = UNSET


class WebhookDeliveryDict(TypedDict):
    id: NotRequired[UUID]
    event: NotRequired[str]
    event_id: NotRequired[UUID]
    status: NotRequired[StatusAidellyPublicWebhooksApiOrStr]
    attempt_count: NotRequired[int]
    last_status_code: NotRequired[int | None]
    last_error: NotRequired[str | None]
    next_attempt_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
