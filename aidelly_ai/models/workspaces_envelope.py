from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_workspaces_api import DataAidellyPublicWorkspacesApi, DataAidellyPublicWorkspacesApiDict


class WorkspacesEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataAidellyPublicWorkspacesApi] = UNSET


class WorkspacesEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataAidellyPublicWorkspacesApiDict]
