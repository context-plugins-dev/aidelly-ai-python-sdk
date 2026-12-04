from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace import Workspace, WorkspaceDict


class DataWithWorkspace(SdkBaseModel):
    workspace: Optional[Workspace] = UNSET
    """A workspace object representing an Aidelly workspace"""


class DataWithWorkspaceDict(TypedDict):
    workspace: NotRequired[WorkspaceDict]
