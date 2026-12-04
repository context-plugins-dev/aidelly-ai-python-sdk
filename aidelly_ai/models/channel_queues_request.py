from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChannelQueuesRequest(SdkBaseModel):
    platform: str
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """Optional; platform-specific account ID"""


class ChannelQueuesRequestDict(TypedDict):
    platform: str
    account_id: NotRequired[str]
