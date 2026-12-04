from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kind_aidelly_public_workspaces_api import KindAidellyPublicWorkspacesApiOrStr
from .enums.workspace_type import WorkspaceTypeOrStr


class WorkspacesRequestUpdateWorkspace(SdkBaseModel):
    name: Optional[str] = UNSET
    archived: Optional[bool] = UNSET
    kind: Optional[KindAidellyPublicWorkspacesApiOrStr] = UNSET
    workspace_type: Optional[WorkspaceTypeOrStr] = UNSET


class WorkspacesRequestUpdateWorkspaceDict(TypedDict):
    name: NotRequired[str]
    archived: NotRequired[bool]
    kind: NotRequired[KindAidellyPublicWorkspacesApiOrStr]
    workspace_type: NotRequired[WorkspaceTypeOrStr]
