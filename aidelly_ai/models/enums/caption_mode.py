from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CaptionMode(str, Enum):
    INHERIT = "inherit"
    CUSTOM_TEMPLATE = "custom_template"

    __str__ = str.__str__


CaptionModeOrStr: TypeAlias = Annotated[CaptionMode | str, open_enum_validator(CaptionMode)]
