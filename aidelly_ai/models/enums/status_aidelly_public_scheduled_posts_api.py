from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAidellyPublicScheduledPostsApi(str, Enum):
    CANCELED = "canceled"

    __str__ = str.__str__


StatusAidellyPublicScheduledPostsApiOrStr: TypeAlias = Annotated[
    StatusAidellyPublicScheduledPostsApi | str, open_enum_validator(StatusAidellyPublicScheduledPostsApi)
]
