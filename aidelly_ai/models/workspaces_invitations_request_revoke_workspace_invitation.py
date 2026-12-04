from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkspacesInvitationsRequestRevokeWorkspaceInvitation(SdkBaseModel):
    invitation_id: UUID


class WorkspacesInvitationsRequestRevokeWorkspaceInvitationDict(TypedDict):
    invitation_id: UUID
