from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .draft import Draft, DraftDict


class DataDraftEnvelope(SdkBaseModel):
    draft: Optional[Draft] = UNSET


class DataDraftEnvelopeDict(TypedDict):
    draft: NotRequired[DraftDict]
