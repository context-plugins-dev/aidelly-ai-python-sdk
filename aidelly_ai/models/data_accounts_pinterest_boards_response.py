from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .board import Board, BoardDict


class DataAccountsPinterestBoardsResponse(SdkBaseModel):
    boards: Optional[list[Board]] = UNSET
    bookmark: OptionalNullable[str] = UNSET
    connection_id: Optional[UUID] = UNSET


class DataAccountsPinterestBoardsResponseDict(TypedDict):
    boards: NotRequired[list[BoardDict]]
    bookmark: NotRequired[str | None]
    connection_id: NotRequired[UUID]
