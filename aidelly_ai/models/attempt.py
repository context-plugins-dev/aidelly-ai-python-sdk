from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.outcome import OutcomeOrStr


class Attempt(SdkBaseModel):
    id: Optional[UUID] = UNSET
    workspace_id: OptionalNullable[UUID] = UNSET
    platform: Optional[str] = UNSET
    initiated_by_user_id: OptionalNullable[UUID] = UNSET
    outcome: Optional[OutcomeOrStr] = UNSET
    error_code: OptionalNullable[str] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET


class AttemptDict(TypedDict):
    id: NotRequired[UUID]
    workspace_id: NotRequired[UUID | None]
    platform: NotRequired[str]
    initiated_by_user_id: NotRequired[UUID | None]
    outcome: NotRequired[OutcomeOrStr]
    error_code: NotRequired[str | None]
    created_at: NotRequired[RFC3339DateTime]
