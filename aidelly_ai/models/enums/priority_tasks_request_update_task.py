from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriorityTasksRequestUpdateTask(str, Enum):
    """Task priority."""

    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"

    __str__ = str.__str__


PriorityTasksRequestUpdateTaskOrStr: TypeAlias = Annotated[
    PriorityTasksRequestUpdateTask | str, open_enum_validator(PriorityTasksRequestUpdateTask)
]
