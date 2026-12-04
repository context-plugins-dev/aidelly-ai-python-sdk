from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTasksRequestUpdateTask(str, Enum):
    """Task status."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"
    CANCELED = "canceled"

    __str__ = str.__str__


StatusTasksRequestUpdateTaskOrStr: TypeAlias = Annotated[
    StatusTasksRequestUpdateTask | str, open_enum_validator(StatusTasksRequestUpdateTask)
]
