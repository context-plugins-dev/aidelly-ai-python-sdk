from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class LinkData(SdkBaseModel):
    id: Optional[UUID] = UNSET
    label: Optional[str] = UNSET
    is_enabled: Optional[bool] = UNSET
    client_email: OptionalNullable[EmailStr] = UNSET
    expires_at: OptionalNullable[RFC3339DateTime] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET


class LinkDataDict(TypedDict):
    id: NotRequired[UUID]
    label: NotRequired[str]
    is_enabled: NotRequired[bool]
    client_email: NotRequired[EmailStr | None]
    expires_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
