from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeListBrainEntries(str, Enum):
    WORKSPACE = "workspace"
    AGENCY = "agency"

    __str__ = str.__str__


ScopeListBrainEntriesOrStr: TypeAlias = Annotated[
    ScopeListBrainEntries | str, open_enum_validator(ScopeListBrainEntries)
]
