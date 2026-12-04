from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role import RoleOrStr


class WorkspacesMembersRequest(SdkBaseModel):
    user_id: UUID
    role: RoleOrStr


class WorkspacesMembersRequestDict(TypedDict):
    user_id: UUID
    role: RoleOrStr
