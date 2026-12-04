from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_role_update_response import MemberRoleUpdateResponse, MemberRoleUpdateResponseDict


class WorkspacesMembersResponseUpdateWorkspaceMember(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[MemberRoleUpdateResponse] = UNSET


class WorkspacesMembersResponseUpdateWorkspaceMemberDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[MemberRoleUpdateResponseDict]
