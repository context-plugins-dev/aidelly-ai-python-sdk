from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_destination_presets_preview_response import (
    DataDestinationPresetsPreviewResponse,
    DataDestinationPresetsPreviewResponseDict,
)


class DestinationPresetsPreviewResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataDestinationPresetsPreviewResponse] = UNSET
    request_id: Optional[str] = UNSET


class DestinationPresetsPreviewResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataDestinationPresetsPreviewResponseDict]
    request_id: NotRequired[str]
