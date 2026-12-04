from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_with_workspace import DataWithWorkspace, DataWithWorkspaceDict


class WorkspacesResponseUpdateWorkspace(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataWithWorkspace] = UNSET


class WorkspacesResponseUpdateWorkspaceDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataWithWorkspaceDict]
