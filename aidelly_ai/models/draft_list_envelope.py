from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_drafts_api import DataAidellyPublicDraftsApi, DataAidellyPublicDraftsApiDict


class DraftListEnvelope(SdkBaseModel):
    success: bool
    request_id: UUID
    data: Optional[DataAidellyPublicDraftsApi] = UNSET


class DraftListEnvelopeDict(TypedDict):
    success: bool
    request_id: UUID
    data: NotRequired[DataAidellyPublicDraftsApiDict]
