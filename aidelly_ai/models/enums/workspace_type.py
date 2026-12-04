from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WorkspaceType(str, Enum):
    TRADITIONAL = "traditional"
    AGENTIC = "agentic"

    __str__ = str.__str__


WorkspaceTypeOrStr: TypeAlias = Annotated[WorkspaceType | str, open_enum_validator(WorkspaceType)]
