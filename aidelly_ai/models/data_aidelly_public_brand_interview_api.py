from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .brand_interview_question import BrandInterviewQuestion, BrandInterviewQuestionDict


class DataAidellyPublicBrandInterviewApi(SdkBaseModel):
    questions: Optional[list[BrandInterviewQuestion]] = UNSET


class DataAidellyPublicBrandInterviewApiDict(TypedDict):
    questions: NotRequired[list[BrandInterviewQuestionDict]]
