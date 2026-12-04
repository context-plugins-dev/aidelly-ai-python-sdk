from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record import Record, RecordDict


class DnsInstructions(SdkBaseModel):
    """DNS records required for domain verification."""

    provider: Optional[str] = UNSET
    """DNS provider (e.g., 'vercel')."""

    hostname: Optional[str] = UNSET
    """Hostname to configure."""

    records: Optional[list[Record]] = UNSET
    fallback_records: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="fallbackRecords")
    """Alternative DNS records if primary fails."""


class DnsInstructionsDict(TypedDict):
    provider: NotRequired[str]
    hostname: NotRequired[str]
    records: NotRequired[list[RecordDict]]
    fallback_records: NotRequired[list[dict[str, Any]]]
