from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State(str, Enum):
    QUEUED = "queued"
    SCHEDULED = "scheduled"
    PENDING_APPROVAL = "pending_approval"

    __str__ = str.__str__


StateOrStr: TypeAlias = Annotated[State | str, open_enum_validator(State)]
