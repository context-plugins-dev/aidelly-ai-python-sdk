from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ClientReviewLinksRequest(SdkBaseModel):
    label: str
    """Human-readable name for the link"""

    client_email: Optional[EmailStr] = UNSET
    """Optional client email for notifications"""

    expires_at: Optional[RFC3339DateTime] = UNSET
    """Optional expiration timestamp in ISO 8601 format"""


class ClientReviewLinksRequestDict(TypedDict):
    label: str
    client_email: NotRequired[EmailStr]
    expires_at: NotRequired[RFC3339DateTime]
