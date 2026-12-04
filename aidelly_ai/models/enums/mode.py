from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    IMMEDIATE = "immediate"
    SCHEDULED = "scheduled"
    PENDING_APPROVAL = "pending_approval"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
