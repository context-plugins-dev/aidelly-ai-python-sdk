from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_delete_response import MemberDeleteResponse, MemberDeleteResponseDict


class WorkspacesMembersResponseRemoveWorkspaceMember(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[MemberDeleteResponse] = UNSET


class WorkspacesMembersResponseRemoveWorkspaceMemberDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[MemberDeleteResponseDict]
