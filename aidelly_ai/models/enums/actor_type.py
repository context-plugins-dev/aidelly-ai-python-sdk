from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActorType(str, Enum):
    """Type of actor that performed the action."""

    USER = "user"
    SYSTEM = "system"
    API = "api"
    AUTOMATION = "automation"

    __str__ = str.__str__


ActorTypeOrStr: TypeAlias = Annotated[ActorType | str, open_enum_validator(ActorType)]
