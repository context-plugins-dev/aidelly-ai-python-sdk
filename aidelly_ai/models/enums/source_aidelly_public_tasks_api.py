from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceAidellyPublicTasksApi(str, Enum):
    MANUAL = "manual"
    SUGGESTION = "suggestion"
    RECURRING = "recurring"

    __str__ = str.__str__


SourceAidellyPublicTasksApiOrStr: TypeAlias = Annotated[
    SourceAidellyPublicTasksApi | str, open_enum_validator(SourceAidellyPublicTasksApi)
]
