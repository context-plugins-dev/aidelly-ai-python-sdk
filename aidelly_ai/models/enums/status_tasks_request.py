from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTasksRequest(str, Enum):
    """Task status (default "todo")."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"
    CANCELED = "canceled"

    __str__ = str.__str__


StatusTasksRequestOrStr: TypeAlias = Annotated[StatusTasksRequest | str, open_enum_validator(StatusTasksRequest)]
