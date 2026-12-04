from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogoTextFontFormat(str, Enum):
    """Font file format."""

    WOFF2 = "woff2"
    WOFF = "woff"
    TTF = "ttf"
    OTF = "otf"

    __str__ = str.__str__


LogoTextFontFormatOrStr: TypeAlias = Annotated[LogoTextFontFormat | str, open_enum_validator(LogoTextFontFormat)]
