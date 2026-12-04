from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .webhook_delivery import WebhookDelivery, WebhookDeliveryDict


class WebhookDeliveriesListResponse(SdkBaseModel):
    items: Optional[list[WebhookDelivery]] = UNSET
    count: Optional[int] = UNSET
    cursor: OptionalNullable[str] = UNSET
    next_cursor: OptionalNullable[str] = UNSET


class WebhookDeliveriesListResponseDict(TypedDict):
    items: NotRequired[list[WebhookDeliveryDict]]
    count: NotRequired[int]
    cursor: NotRequired[str | None]
    next_cursor: NotRequired[str | None]
