from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .dns_instructions import DnsInstructions, DnsInstructionsDict
from .enums.status_aidelly_public_white_label_api import StatusAidellyPublicWhiteLabelApiOrStr


class WhiteLabelDomainWhiteLabelConfig(SdkBaseModel):
    """Current custom domain status and DNS instructions (read-only)."""

    hostname: OptionalNullable[str] = UNSET
    """Custom domain hostname."""

    status: Optional[StatusAidellyPublicWhiteLabelApiOrStr] = UNSET
    """Domain verification status."""

    verified_at: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO timestamp when domain was verified."""

    dns_instructions: OptionalNullable[DnsInstructions] = UNSET
    """DNS records required for domain verification."""


class WhiteLabelDomainWhiteLabelConfigDict(TypedDict):
    hostname: NotRequired[str | None]
    status: NotRequired[StatusAidellyPublicWhiteLabelApiOrStr]
    verified_at: NotRequired[RFC3339DateTime | None]
    dns_instructions: NotRequired[DnsInstructionsDict | None]
