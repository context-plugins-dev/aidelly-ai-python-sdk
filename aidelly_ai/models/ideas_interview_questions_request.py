from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdeasInterviewQuestionsRequest(SdkBaseModel):
    count: int = 8
    steer: Optional[str] = UNSET
    """Optional steering hint to bias the question set."""


class IdeasInterviewQuestionsRequestDict(TypedDict):
    count: NotRequired[int]
    steer: NotRequired[str]
