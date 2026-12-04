from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerEvent(str, Enum):
    COMMENT = "comment"
    DM = "dm"

    __str__ = str.__str__


TriggerEventOrStr: TypeAlias = Annotated[TriggerEvent | str, open_enum_validator(TriggerEvent)]
