from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdeaStatus(str, Enum):
    ACTIVE = "active"
    ARCHIVED = "archived"

    __str__ = str.__str__


IdeaStatusOrStr: TypeAlias = Annotated[IdeaStatus | str, open_enum_validator(IdeaStatus)]
