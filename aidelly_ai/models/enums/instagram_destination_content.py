from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstagramDestinationContent(str, Enum):
    """Instagram destination for posts. Use "stories" for Story-only or "post_stories" for feed + Story."""

    POST = "post"
    STORIES = "stories"
    POST_STORIES = "post_stories"

    __str__ = str.__str__


InstagramDestinationContentOrStr: TypeAlias = Annotated[
    InstagramDestinationContent | str, open_enum_validator(InstagramDestinationContent)
]
