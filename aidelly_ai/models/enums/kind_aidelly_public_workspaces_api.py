from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindAidellyPublicWorkspacesApi(str, Enum):
    OWN = "own"
    CLIENT = "client"

    __str__ = str.__str__


KindAidellyPublicWorkspacesApiOrStr: TypeAlias = Annotated[
    KindAidellyPublicWorkspacesApi | str, open_enum_validator(KindAidellyPublicWorkspacesApi)
]
