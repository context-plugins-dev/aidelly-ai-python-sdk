from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MediaKind(str, Enum):
    NONE = "none"
    IMAGE = "image"
    VIDEO = "video"
    CAROUSEL = "carousel"

    __str__ = str.__str__


MediaKindOrStr: TypeAlias = Annotated[MediaKind | str, open_enum_validator(MediaKind)]
