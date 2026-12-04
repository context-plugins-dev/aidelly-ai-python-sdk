from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriorityTasksRequest(str, Enum):
    """Task priority (default "normal")."""

    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"

    __str__ = str.__str__


PriorityTasksRequestOrStr: TypeAlias = Annotated[PriorityTasksRequest | str, open_enum_validator(PriorityTasksRequest)]
