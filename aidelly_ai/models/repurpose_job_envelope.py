from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_repurpose_job_envelope import DataRepurposeJobEnvelope, DataRepurposeJobEnvelopeDict


class RepurposeJobEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: DataRepurposeJobEnvelope


class RepurposeJobEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: DataRepurposeJobEnvelopeDict
