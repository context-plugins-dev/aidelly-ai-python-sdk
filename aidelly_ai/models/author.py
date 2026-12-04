from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Author(SdkBaseModel):
    id: Optional[str] = UNSET
    """User ID or "client" for client-authored comments"""

    name: OptionalNullable[str] = UNSET
    """Author display name"""

    email: OptionalNullable[str] = UNSET
    """Author email address"""

    avatar_url: OptionalNullable[str] = UNSET
    """Author avatar URL"""


class AuthorDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str | None]
    email: NotRequired[str | None]
    avatar_url: NotRequired[str | None]
