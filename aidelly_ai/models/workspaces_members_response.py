from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memberships_list_response import MembershipsListResponse, MembershipsListResponseDict


class WorkspacesMembersResponse(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[MembershipsListResponse] = UNSET


class WorkspacesMembersResponseDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[MembershipsListResponseDict]
