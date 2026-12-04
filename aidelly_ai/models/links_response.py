from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_links_api import DataAidellyPublicLinksApi, DataAidellyPublicLinksApiDict


class LinksResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicLinksApi] = UNSET
    request_id: Optional[str] = UNSET


class LinksResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicLinksApiDict]
    request_id: NotRequired[str]
