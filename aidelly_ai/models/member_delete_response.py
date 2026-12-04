from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemberDeleteResponse(SdkBaseModel):
    user_id: Optional[UUID] = UNSET
    workspace_id: Optional[UUID] = UNSET


class MemberDeleteResponseDict(TypedDict):
    user_id: NotRequired[UUID]
    workspace_id: NotRequired[UUID]
