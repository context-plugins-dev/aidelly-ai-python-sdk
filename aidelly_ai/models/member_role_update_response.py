from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role import RoleOrStr


class MemberRoleUpdateResponse(SdkBaseModel):
    user_id: Optional[UUID] = UNSET
    role: Optional[RoleOrStr] = UNSET


class MemberRoleUpdateResponseDict(TypedDict):
    user_id: NotRequired[UUID]
    role: NotRequired[RoleOrStr]
