from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformAidellyPublicCreatorsApi(str, Enum):
    X = "x"
    YOUTUBE = "youtube"
    THREADS = "threads"
    BLUESKY = "bluesky"
    PINTEREST = "pinterest"

    __str__ = str.__str__


PlatformAidellyPublicCreatorsApiOrStr: TypeAlias = Annotated[
    PlatformAidellyPublicCreatorsApi | str, open_enum_validator(PlatformAidellyPublicCreatorsApi)
]
