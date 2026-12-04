from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .repurpose_job import RepurposeJob, RepurposeJobDict


class DataRepurposeJobEnvelope(SdkBaseModel):
    job: RepurposeJob


class DataRepurposeJobEnvelopeDict(TypedDict):
    job: RepurposeJobDict
