from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.caption_mode import CaptionModeOrStr


class Transform(SdkBaseModel):
    caption_mode: Optional[CaptionModeOrStr] = Field(default=UNSET, alias="captionMode")
    caption_template: Optional[str] = Field(default=UNSET, alias="captionTemplate")
    hashtag_swap: Optional[list[str]] = Field(default=UNSET, alias="hashtagSwap")
    append_utm: Optional[bool] = Field(default=UNSET, alias="appendUtm")
    offset_seconds: Optional[float] = Field(default=UNSET, alias="offsetSeconds")


class TransformDict(TypedDict):
    caption_mode: NotRequired[CaptionModeOrStr]
    caption_template: NotRequired[str]
    hashtag_swap: NotRequired[list[str]]
    append_utm: NotRequired[bool]
    offset_seconds: NotRequired[float]
