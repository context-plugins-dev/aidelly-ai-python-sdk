from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_client_review_links_response import DataClientReviewLinksResponse, DataClientReviewLinksResponseDict


class ClientReviewLinksResponseCreateClientReviewLink(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataClientReviewLinksResponse] = UNSET
    request_id: Optional[str] = UNSET


class ClientReviewLinksResponseCreateClientReviewLinkDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataClientReviewLinksResponseDict]
    request_id: NotRequired[str]
