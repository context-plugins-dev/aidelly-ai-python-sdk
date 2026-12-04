from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_destination_presets_api import (
    DataAidellyPublicDestinationPresetsApi,
    DataAidellyPublicDestinationPresetsApiDict,
)


class DestinationPresetsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicDestinationPresetsApi] = UNSET
    request_id: Optional[str] = UNSET


class DestinationPresetsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicDestinationPresetsApiDict]
    request_id: NotRequired[str]
