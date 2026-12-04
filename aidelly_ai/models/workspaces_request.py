from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.workspace_type import WorkspaceTypeOrStr


class WorkspacesRequest(SdkBaseModel):
    name: str
    workspace_type: Optional[WorkspaceTypeOrStr] = UNSET


class WorkspacesRequestDict(TypedDict):
    name: str
    workspace_type: NotRequired[WorkspaceTypeOrStr]
