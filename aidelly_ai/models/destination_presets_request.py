from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_destination_presets_request import ChannelDestinationPresetsRequest, ChannelDestinationPresetsRequestDict
from .defaults_destination_presets_request import (
    DefaultsDestinationPresetsRequest,
    DefaultsDestinationPresetsRequestDict,
)


class DestinationPresetsRequest(SdkBaseModel):
    name: str
    """Preset name"""

    channels: list[ChannelDestinationPresetsRequest]
    """Per-channel transformations"""

    defaults: Optional[DefaultsDestinationPresetsRequest] = UNSET
    """Default transformations for all channels"""


class DestinationPresetsRequestDict(TypedDict):
    name: str
    channels: list[ChannelDestinationPresetsRequestDict]
    defaults: NotRequired[DefaultsDestinationPresetsRequestDict]
