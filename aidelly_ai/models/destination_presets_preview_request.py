from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .source import Source, SourceDict


class DestinationPresetsPreviewRequest(SdkBaseModel):
    source: Source


class DestinationPresetsPreviewRequestDict(TypedDict):
    source: SourceDict
