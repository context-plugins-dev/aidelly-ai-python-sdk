from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Mention(SdkBaseModel):
    user_id: Optional[UUID] = UNSET
    name: OptionalNullable[str] = UNSET


class MentionDict(TypedDict):
    user_id: NotRequired[UUID]
    name: NotRequired[str | None]
