from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMedium(str, Enum):
    IMAGE = "image"
    VIDEO = "video"
    GIF = "gif"
    DOCUMENT = "document"

    __str__ = str.__str__


TypeMediumOrStr: TypeAlias = Annotated[TypeMedium | str, open_enum_validator(TypeMedium)]
