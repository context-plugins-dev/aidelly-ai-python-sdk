from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FacebookDestinationContent(str, Enum):
    """Facebook destination for posts. Use "stories" for a Page Story only or "post_stories" for feed + Story. Behind
    the FACEBOOK_STORIES_ENABLED feature flag."""

    POST = "post"
    STORIES = "stories"
    POST_STORIES = "post_stories"

    __str__ = str.__str__


FacebookDestinationContentOrStr: TypeAlias = Annotated[
    FacebookDestinationContent | str, open_enum_validator(FacebookDestinationContent)
]
