from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Record(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """DNS record type (CNAME, A, TXT, MX)."""

    name: Optional[str] = UNSET
    """Record name or @ for root."""

    value: Optional[str] = UNSET
    """Record value."""

    ttl: OptionalNullable[str] = UNSET
    """Time to live."""

    priority: OptionalNullable[int] = UNSET
    """Priority for MX records."""

    reason: OptionalNullable[str] = UNSET
    """Why this record is needed."""


class RecordDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    value: NotRequired[str]
    ttl: NotRequired[str | None]
    priority: NotRequired[int | None]
    reason: NotRequired[str | None]
