from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .public_workspace import PublicWorkspace, PublicWorkspaceDict


class DataAidellyPublicWorkspacesApi(SdkBaseModel):
    workspaces: Optional[list[PublicWorkspace]] = UNSET
    count: Optional[int] = UNSET
    current_workspace_id: OptionalNullable[UUID] = UNSET


class DataAidellyPublicWorkspacesApiDict(TypedDict):
    workspaces: NotRequired[list[PublicWorkspaceDict]]
    count: NotRequired[int]
    current_workspace_id: NotRequired[UUID | None]
