from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActorTypeListActivity(str, Enum):
    USER = "user"
    SYSTEM = "system"
    API = "api"
    AUTOMATION = "automation"

    __str__ = str.__str__


ActorTypeListActivityOrStr: TypeAlias = Annotated[
    ActorTypeListActivity | str, open_enum_validator(ActorTypeListActivity)
]
