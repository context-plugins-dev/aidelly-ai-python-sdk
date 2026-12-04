from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultsDestinationPresetsRequest(SdkBaseModel):
    """Default transformations for all channels"""

    caption_template: Optional[str] = Field(default=UNSET, alias="captionTemplate")
    append_utm: Optional[bool] = Field(default=UNSET, alias="appendUtm")
    offset_seconds: Optional[float] = Field(default=UNSET, alias="offsetSeconds")


class DefaultsDestinationPresetsRequestDict(TypedDict):
    caption_template: NotRequired[str]
    append_utm: NotRequired[bool]
    offset_seconds: NotRequired[float]
