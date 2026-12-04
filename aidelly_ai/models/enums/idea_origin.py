from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdeaOrigin(str, Enum):
    """How the idea was started."""

    BLANK = "blank"
    PROMPT = "prompt"
    TRENDING_TOPIC = "trending_topic"

    __str__ = str.__str__


IdeaOriginOrStr: TypeAlias = Annotated[IdeaOrigin | str, open_enum_validator(IdeaOrigin)]
