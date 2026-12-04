from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Stage(str, Enum):
    NEW = "new"
    ENGAGED = "engaged"
    QUALIFYING = "qualifying"
    QUALIFIED = "qualified"
    DISQUALIFIED = "disqualified"

    __str__ = str.__str__


StageOrStr: TypeAlias = Annotated[Stage | str, open_enum_validator(Stage)]
