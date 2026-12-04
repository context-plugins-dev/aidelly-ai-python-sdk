from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel
from .enums.section import SectionOrStr


class ReportsRequest(SdkBaseModel):
    title: str
    date_range_start: Date = Field(alias="dateRangeStart")
    date_range_end: Date = Field(alias="dateRangeEnd")
    sections: Optional[list[SectionOrStr]] = UNSET
    commentary: Optional[str] = UNSET
    template_id: Optional[UUID] = Field(default=UNSET, alias="templateId")
    include_comparison: bool = Field(default=False, alias="includeComparison")


class ReportsRequestDict(TypedDict):
    title: str
    date_range_start: Date
    date_range_end: Date
    sections: NotRequired[list[SectionOrStr]]
    commentary: NotRequired[str]
    template_id: NotRequired[UUID]
    include_comparison: NotRequired[bool]
