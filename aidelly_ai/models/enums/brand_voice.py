from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BrandVoice(str, Enum):
    PROFESSIONAL = "professional"
    FRIENDLY = "friendly"
    CASUAL = "casual"
    AUTHORITATIVE = "authoritative"
    PLAYFUL = "playful"

    __str__ = str.__str__


BrandVoiceOrStr: TypeAlias = Annotated[BrandVoice | str, open_enum_validator(BrandVoice)]
