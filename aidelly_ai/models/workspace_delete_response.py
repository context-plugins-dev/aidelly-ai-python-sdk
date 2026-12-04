from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspaceDeleteResponse(SdkBaseModel):
    workspace_id: Optional[UUID] = UNSET
    deleted: Optional[bool] = UNSET


class WorkspaceDeleteResponseDict(TypedDict):
    workspace_id: NotRequired[UUID]
    deleted: NotRequired[bool]
