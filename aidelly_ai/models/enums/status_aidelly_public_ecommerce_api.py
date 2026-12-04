from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAidellyPublicEcommerceApi(str, Enum):
    ACTIVE = "active"
    SYNCING = "syncing"
    ERRORED = "errored"
    DISCONNECTED = "disconnected"

    __str__ = str.__str__


StatusAidellyPublicEcommerceApiOrStr: TypeAlias = Annotated[
    StatusAidellyPublicEcommerceApi | str, open_enum_validator(StatusAidellyPublicEcommerceApi)
]
