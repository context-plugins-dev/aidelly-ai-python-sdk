from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Link(SdkBaseModel):
    id: Optional[UUID] = UNSET
    label: OptionalNullable[str] = UNSET
    is_enabled: Optional[bool] = UNSET
    client_email: OptionalNullable[EmailStr] = UNSET
    expires_at: OptionalNullable[RFC3339DateTime] = UNSET
    view_count: Optional[int] = UNSET
    last_viewed_at: OptionalNullable[RFC3339DateTime] = UNSET
    revoked_at: OptionalNullable[RFC3339DateTime] = UNSET
    created_at: Optional[RFC3339DateTime] = UNSET
    updated_at: Optional[RFC3339DateTime] = UNSET


class LinkDict(TypedDict):
    id: NotRequired[UUID]
    label: NotRequired[str | None]
    is_enabled: NotRequired[bool]
    client_email: NotRequired[EmailStr | None]
    expires_at: NotRequired[RFC3339DateTime | None]
    view_count: NotRequired[int]
    last_viewed_at: NotRequired[RFC3339DateTime | None]
    revoked_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
