from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .preset_data import PresetData, PresetDataDict


class DataDestinationPresetsResponse(SdkBaseModel):
    preset: Optional[PresetData] = UNSET


class DataDestinationPresetsResponseDict(TypedDict):
    preset: NotRequired[PresetDataDict]
