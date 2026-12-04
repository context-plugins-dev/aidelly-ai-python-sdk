from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_destination_presets_response import DataDestinationPresetsResponse, DataDestinationPresetsResponseDict


class DestinationPresetsResponseCreateDestinationPreset(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataDestinationPresetsResponse] = UNSET
    request_id: Optional[str] = UNSET


class DestinationPresetsResponseCreateDestinationPresetDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataDestinationPresetsResponseDict]
    request_id: NotRequired[str]
