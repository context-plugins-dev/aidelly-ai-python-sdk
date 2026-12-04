from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAidellyPublicPostsApi(str, Enum):
    """Attachment kind. Optional — resolved from the media-library row when omitted. ``document`` is LinkedIn-only."""

    IMAGE = "image"
    VIDEO = "video"
    GIF = "gif"
    DOCUMENT = "document"

    __str__ = str.__str__


TypeAidellyPublicPostsApiOrStr: TypeAlias = Annotated[
    TypeAidellyPublicPostsApi | str, open_enum_validator(TypeAidellyPublicPostsApi)
]
