from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Cadence(str, Enum):
    WEEKLY = "weekly"
    MONTHLY = "monthly"

    __str__ = str.__str__


CadenceOrStr: TypeAlias = Annotated[Cadence | str, open_enum_validator(Cadence)]
