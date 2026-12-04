from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_workspaces_response import DataWorkspacesResponse, DataWorkspacesResponseDict


class WorkspacesResponse(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataWorkspacesResponse] = UNSET


class WorkspacesResponseDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataWorkspacesResponseDict]
