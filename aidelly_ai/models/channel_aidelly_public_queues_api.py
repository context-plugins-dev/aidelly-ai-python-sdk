from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChannelAidellyPublicQueuesApi(SdkBaseModel):
    platform: Optional[str] = UNSET
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")


class ChannelAidellyPublicQueuesApiDict(TypedDict):
    platform: NotRequired[str]
    account_id: NotRequired[str]
