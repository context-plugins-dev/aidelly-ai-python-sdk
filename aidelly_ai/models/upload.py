from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Upload(SdkBaseModel):
    signed_url: OptionalNullable[str] = UNSET
    """One-time write URL for uploading bytes only. Do not use for post publishing."""

    token: OptionalNullable[str] = UNSET
    path: Optional[str] = UNSET


class UploadDict(TypedDict):
    signed_url: NotRequired[str | None]
    token: NotRequired[str | None]
    path: NotRequired[str]
