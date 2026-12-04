from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientReviewLinksResponseRevokeClientReviewLink(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[dict[str, Any]] = UNSET
    request_id: Optional[str] = UNSET


class ClientReviewLinksResponseRevokeClientReviewLinkDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[dict[str, Any]]
    request_id: NotRequired[str]
