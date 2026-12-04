from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    VOICE = "voice"
    AUDIENCE = "audience"
    OFFER = "offer"
    PROOF = "proof"
    STORY = "story"
    BELIEF = "belief"
    PILLAR = "pillar"
    LESSON = "lesson"
    FACT = "fact"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
