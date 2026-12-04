from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DelayMinutes(int, Enum):
    """Minutes to wait after the main publish before posting the comment. Fully honored on scheduled posts (Inngest
    sleep); best-effort on immediate publishes."""

    VALUE_0 = 0
    VALUE_5 = 5
    VALUE_30 = 30
    VALUE_60 = 60
    VALUE_360 = 360
    VALUE_1440 = 1440

    __str__ = str.__str__


DelayMinutesOrInt: TypeAlias = Annotated[DelayMinutes | int, open_enum_validator(DelayMinutes)]
