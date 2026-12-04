from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FacebookDestination(str, Enum):
    """Facebook-only destination. Use post for feed only, stories for a Page Story only, or post_stories for both.
    Behind the FACEBOOK_STORIES_ENABLED feature flag - requests that set it while the flag is off are rejected with a
    validation error."""

    POST = "post"
    STORIES = "stories"
    POST_STORIES = "post_stories"

    __str__ = str.__str__


FacebookDestinationOrStr: TypeAlias = Annotated[FacebookDestination | str, open_enum_validator(FacebookDestination)]
