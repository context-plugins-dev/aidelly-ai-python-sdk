from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace import Workspace, WorkspaceDict
from .workspace_limits import WorkspaceLimits, WorkspaceLimitsDict


class DataWorkspacesResponse(SdkBaseModel):
    workspace: Optional[Workspace] = UNSET
    """A workspace object representing an Aidelly workspace"""

    limits: Optional[WorkspaceLimits] = UNSET
    """Usage limits for a workspace"""


class DataWorkspacesResponseDict(TypedDict):
    workspace: NotRequired[WorkspaceDict]
    limits: NotRequired[WorkspaceLimitsDict]
