from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_delete_response import WorkspaceDeleteResponse, WorkspaceDeleteResponseDict


class WorkspacesResponseDeleteWorkspace(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[WorkspaceDeleteResponse] = UNSET


class WorkspacesResponseDeleteWorkspaceDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[WorkspaceDeleteResponseDict]
