from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DmAutomation(SdkBaseModel):
    keyword: Optional[str] = UNSET
    message: Optional[str] = UNSET
    link: Optional[str] = UNSET
    comment_reply: Optional[str] = Field(default=UNSET, alias="commentReply")


class DmAutomationDict(TypedDict):
    keyword: NotRequired[str]
    message: NotRequired[str]
    link: NotRequired[str]
    comment_reply: NotRequired[str]
