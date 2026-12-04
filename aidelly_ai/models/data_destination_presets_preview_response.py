from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .preview import Preview, PreviewDict


class DataDestinationPresetsPreviewResponse(SdkBaseModel):
    preview: Optional[Preview] = UNSET


class DataDestinationPresetsPreviewResponseDict(TypedDict):
    preview: NotRequired[PreviewDict]
