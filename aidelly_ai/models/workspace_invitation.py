from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.role import RoleOrStr


class WorkspaceInvitation(SdkBaseModel):
    """A pending workspace invitation"""

    id: Optional[UUID] = UNSET
    email: Optional[EmailStr] = UNSET
    role: Optional[RoleOrStr] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET
    expires_at: Optional[RFC3339DateTime] = UNSET


class WorkspaceInvitationDict(TypedDict):
    id: NotRequired[UUID]
    email: NotRequired[EmailStr]
    role: NotRequired[RoleOrStr]
    created_at: NotRequired[RFC3339DateTime]
    expires_at: NotRequired[RFC3339DateTime]
