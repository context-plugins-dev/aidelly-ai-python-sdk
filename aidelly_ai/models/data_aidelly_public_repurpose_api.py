from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .repurpose_job import RepurposeJob, RepurposeJobDict


class DataAidellyPublicRepurposeApi(SdkBaseModel):
    jobs: list[RepurposeJob]


class DataAidellyPublicRepurposeApiDict(TypedDict):
    jobs: list[RepurposeJobDict]
