from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_client_review_links_api import (
    DataAidellyPublicClientReviewLinksApi,
    DataAidellyPublicClientReviewLinksApiDict,
)


class ClientReviewLinksResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicClientReviewLinksApi] = UNSET
    request_id: Optional[str] = UNSET


class ClientReviewLinksResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicClientReviewLinksApiDict]
    request_id: NotRequired[str]
