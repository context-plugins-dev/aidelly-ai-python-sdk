from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstagramDestination(str, Enum):
    """Instagram-only destination. Use post for feed only, stories for Stories only, or post_stories for both feed and
    Stories."""

    POST = "post"
    STORIES = "stories"
    POST_STORIES = "post_stories"

    __str__ = str.__str__


InstagramDestinationOrStr: TypeAlias = Annotated[InstagramDestination | str, open_enum_validator(InstagramDestination)]
