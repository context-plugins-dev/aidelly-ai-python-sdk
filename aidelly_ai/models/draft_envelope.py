from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_draft_envelope import DataDraftEnvelope, DataDraftEnvelopeDict


class DraftEnvelope(SdkBaseModel):
    success: bool
    request_id: UUID
    data: Optional[DataDraftEnvelope] = UNSET


class DraftEnvelopeDict(TypedDict):
    success: bool
    request_id: UUID
    data: NotRequired[DataDraftEnvelopeDict]
