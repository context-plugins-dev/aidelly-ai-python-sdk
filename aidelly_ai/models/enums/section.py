from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Section(str, Enum):
    SUMMARY = "summary"
    PLATFORM_BREAKDOWN = "platform_breakdown"
    TOP_POSTS = "top_posts"
    PERIOD_COMPARISON = "period_comparison"
    INSIGHTS = "insights"
    COMMENTARY = "commentary"
    TREND = "trend"

    __str__ = str.__str__


SectionOrStr: TypeAlias = Annotated[Section | str, open_enum_validator(Section)]
