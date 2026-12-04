from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class BrandInterviewQuestion(SdkBaseModel):
    id: str
    prompt: str
    topic: OptionalNullable[str] = UNSET
    rationale: OptionalNullable[str] = UNSET
    """Why this question was generated for the brand."""


class BrandInterviewQuestionDict(TypedDict):
    id: str
    prompt: str
    topic: NotRequired[str | None]
    rationale: NotRequired[str | None]
