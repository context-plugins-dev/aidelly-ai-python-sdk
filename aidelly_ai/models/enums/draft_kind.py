from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DraftKind(str, Enum):
    POST = "post"
    THREAD = "thread"

    __str__ = str.__str__


DraftKindOrStr: TypeAlias = Annotated[DraftKind | str, open_enum_validator(DraftKind)]
