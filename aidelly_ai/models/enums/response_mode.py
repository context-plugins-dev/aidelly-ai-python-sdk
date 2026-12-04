from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResponseMode(str, Enum):
    TEMPLATE = "template"
    AI = "ai"

    __str__ = str.__str__


ResponseModeOrStr: TypeAlias = Annotated[ResponseMode | str, open_enum_validator(ResponseMode)]
