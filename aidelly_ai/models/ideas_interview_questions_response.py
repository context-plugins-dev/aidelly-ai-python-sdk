from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_brand_interview_api import (
    DataAidellyPublicBrandInterviewApi,
    DataAidellyPublicBrandInterviewApiDict,
)


class IdeasInterviewQuestionsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataAidellyPublicBrandInterviewApi] = UNSET
    request_id: Optional[str] = UNSET


class IdeasInterviewQuestionsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataAidellyPublicBrandInterviewApiDict]
    request_id: NotRequired[str]
