from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogoTextFontFormatWhiteLabelRequest(str, Enum):
    """Font file format (woff2, woff, ttf, or otf)."""

    WOFF2 = "woff2"
    WOFF = "woff"
    TTF = "ttf"
    OTF = "otf"

    __str__ = str.__str__


LogoTextFontFormatWhiteLabelRequestOrStr: TypeAlias = Annotated[
    LogoTextFontFormatWhiteLabelRequest | str, open_enum_validator(LogoTextFontFormatWhiteLabelRequest)
]
