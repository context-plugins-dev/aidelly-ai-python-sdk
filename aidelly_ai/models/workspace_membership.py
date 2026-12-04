from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.role import RoleOrStr


class WorkspaceMembership(SdkBaseModel):
    """A workspace member"""

    user_id: Optional[UUID] = UNSET
    name: Optional[str] = UNSET
    email: Optional[EmailStr] = UNSET
    role: Optional[RoleOrStr] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET


class WorkspaceMembershipDict(TypedDict):
    user_id: NotRequired[UUID]
    name: NotRequired[str]
    email: NotRequired[EmailStr]
    role: NotRequired[RoleOrStr]
    created_at: NotRequired[RFC3339DateTime]
