from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invitation_delete_response import InvitationDeleteResponse, InvitationDeleteResponseDict


class WorkspacesInvitationsResponseRevokeWorkspaceInvitation(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[InvitationDeleteResponse] = UNSET


class WorkspacesInvitationsResponseRevokeWorkspaceInvitationDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[InvitationDeleteResponseDict]
