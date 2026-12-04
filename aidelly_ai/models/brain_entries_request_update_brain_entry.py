from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.type import TypeOrStr


class BrainEntriesRequestUpdateBrainEntry(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    title: Optional[str] = UNSET
    content: Optional[str] = UNSET
    tags: Optional[list[str]] = UNSET
    platforms: Optional[list[str]] = UNSET
    importance: Optional[int] = UNSET
    pinned: Optional[bool] = UNSET
    """Pin or unpin the entry. pinned=true is not supported for agency entries (400 BRAIN_AGENCY_PIN_UNSUPPORTED); false
    unpins."""

    valid_until: OptionalNullable[RFC3339DateTime] = UNSET
    """End of validity (ISO 8601 date-time). REST callers may send null to clear it."""


class BrainEntriesRequestUpdateBrainEntryDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    title: NotRequired[str]
    content: NotRequired[str]
    tags: NotRequired[list[str]]
    platforms: NotRequired[list[str]]
    importance: NotRequired[int]
    pinned: NotRequired[bool]
    valid_until: NotRequired[RFC3339DateTime | None]
