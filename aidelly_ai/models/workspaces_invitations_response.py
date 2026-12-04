from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_invitation_response import WorkspaceInvitationResponse, WorkspaceInvitationResponseDict


class WorkspacesInvitationsResponse(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[WorkspaceInvitationResponse] = UNSET


class WorkspacesInvitationsResponseDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[WorkspaceInvitationResponseDict]
