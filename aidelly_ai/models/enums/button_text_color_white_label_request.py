from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ButtonTextColorWhiteLabelRequest(str, Enum):
    """Text/icon color on brand-colored buttons. 'auto' derives from luminance."""

    AUTO = "auto"
    LIGHT = "light"
    DARK = "dark"

    __str__ = str.__str__


ButtonTextColorWhiteLabelRequestOrStr: TypeAlias = Annotated[
    ButtonTextColorWhiteLabelRequest | str, open_enum_validator(ButtonTextColorWhiteLabelRequest)
]
