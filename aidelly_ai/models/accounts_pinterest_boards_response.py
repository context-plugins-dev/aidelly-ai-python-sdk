from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_accounts_pinterest_boards_response import (
    DataAccountsPinterestBoardsResponse,
    DataAccountsPinterestBoardsResponseDict,
)


class AccountsPinterestBoardsResponse(SdkBaseModel):
    success: bool
    request_id: UUID
    data: Optional[DataAccountsPinterestBoardsResponse] = UNSET


class AccountsPinterestBoardsResponseDict(TypedDict):
    success: bool
    request_id: UUID
    data: NotRequired[DataAccountsPinterestBoardsResponseDict]
