from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.email_delivery import EmailDeliveryOrStr


class WorkspaceInvitationResponse(SdkBaseModel):
    invitation_id: Optional[UUID] = UNSET
    expires_at: Optional[RFC3339DateTime] = UNSET
    invitation_url: Optional[str] = UNSET
    email_delivery: Optional[EmailDeliveryOrStr] = UNSET


class WorkspaceInvitationResponseDict(TypedDict):
    invitation_id: NotRequired[UUID]
    expires_at: NotRequired[RFC3339DateTime]
    invitation_url: NotRequired[str]
    email_delivery: NotRequired[EmailDeliveryOrStr]
