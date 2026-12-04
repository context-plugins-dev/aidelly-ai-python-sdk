from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_aidelly_public_repurpose_api import DataAidellyPublicRepurposeApi, DataAidellyPublicRepurposeApiDict


class RepurposeJobListEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: DataAidellyPublicRepurposeApi


class RepurposeJobListEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: DataAidellyPublicRepurposeApiDict
