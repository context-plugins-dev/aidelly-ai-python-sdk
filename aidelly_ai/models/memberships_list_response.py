from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_invitation import WorkspaceInvitation, WorkspaceInvitationDict
from .workspace_membership import WorkspaceMembership, WorkspaceMembershipDict


class MembershipsListResponse(SdkBaseModel):
    memberships: Optional[list[WorkspaceMembership]] = UNSET
    invitations: Optional[list[WorkspaceInvitation]] = UNSET


class MembershipsListResponseDict(TypedDict):
    memberships: NotRequired[list[WorkspaceMembershipDict]]
    invitations: NotRequired[list[WorkspaceInvitationDict]]
