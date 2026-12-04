from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.role_workspaces_invitations_request import (
    RoleWorkspacesInvitationsRequest,
    RoleWorkspacesInvitationsRequestOrStr,
)


class WorkspacesInvitationsRequest(SdkBaseModel):
    email: EmailStr
    role: RoleWorkspacesInvitationsRequestOrStr = RoleWorkspacesInvitationsRequest.MEMBER
    send_email: bool = True


class WorkspacesInvitationsRequestDict(TypedDict):
    email: EmailStr
    role: NotRequired[RoleWorkspacesInvitationsRequestOrStr]
    send_email: NotRequired[bool]
