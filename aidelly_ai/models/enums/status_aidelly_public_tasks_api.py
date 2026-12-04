from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAidellyPublicTasksApi(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"
    CANCELED = "canceled"

    __str__ = str.__str__


StatusAidellyPublicTasksApiOrStr: TypeAlias = Annotated[
    StatusAidellyPublicTasksApi | str, open_enum_validator(StatusAidellyPublicTasksApi)
]
