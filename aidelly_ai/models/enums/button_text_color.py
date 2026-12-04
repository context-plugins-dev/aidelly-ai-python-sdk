from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ButtonTextColor(str, Enum):
    """Text/icon color override for brand-colored buttons."""

    AUTO = "auto"
    LIGHT = "light"
    DARK = "dark"

    __str__ = str.__str__


ButtonTextColorOrStr: TypeAlias = Annotated[ButtonTextColor | str, open_enum_validator(ButtonTextColor)]
