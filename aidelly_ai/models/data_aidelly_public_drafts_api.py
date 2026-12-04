from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .draft import Draft, DraftDict
from .pagination_aidelly_public_drafts_api import PaginationAidellyPublicDraftsApi, PaginationAidellyPublicDraftsApiDict


class DataAidellyPublicDraftsApi(SdkBaseModel):
    drafts: Optional[list[Draft]] = UNSET
    pagination: Optional[PaginationAidellyPublicDraftsApi] = UNSET


class DataAidellyPublicDraftsApiDict(TypedDict):
    drafts: NotRequired[list[DraftDict]]
    pagination: NotRequired[PaginationAidellyPublicDraftsApiDict]
