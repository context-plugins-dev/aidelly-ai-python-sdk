from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class FailedItem(SdkBaseModel):
    id: Optional[str] = UNSET
    platform: Optional[str] = UNSET
    last_error_code: OptionalNullable[str] = Field(default=UNSET, alias="lastErrorCode")
    last_error_message: OptionalNullable[str] = Field(default=UNSET, alias="lastErrorMessage")
    failed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="failedAt")


class FailedItemDict(TypedDict):
    id: NotRequired[str]
    platform: NotRequired[str]
    last_error_code: NotRequired[str | None]
    last_error_message: NotRequired[str | None]
    failed_at: NotRequired[RFC3339DateTime]
