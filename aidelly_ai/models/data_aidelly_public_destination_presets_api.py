from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .pagination import Pagination, PaginationDict
from .preset import Preset, PresetDict


class DataAidellyPublicDestinationPresetsApi(SdkBaseModel):
    presets: Optional[list[Preset]] = UNSET
    pagination: Optional[Pagination] = UNSET
    has_more: Optional[bool] = UNSET
    """Whether another page exists after this one."""

    next_cursor: OptionalNullable[str] = UNSET
    """Opaque cursor for the next page; null on the last page."""


class DataAidellyPublicDestinationPresetsApiDict(TypedDict):
    presets: NotRequired[list[PresetDict]]
    pagination: NotRequired[PaginationDict]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
