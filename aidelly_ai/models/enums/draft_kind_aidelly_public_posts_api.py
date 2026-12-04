from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DraftKindAidellyPublicPostsApi(str, Enum):
    """Indicates whether the composer authored a single post or a thread. Optional — when omitted, threads are inferred
    from ``thread.parts.length > 1``."""

    POST = "post"
    THREAD = "thread"

    __str__ = str.__str__


DraftKindAidellyPublicPostsApiOrStr: TypeAlias = Annotated[
    DraftKindAidellyPublicPostsApi | str, open_enum_validator(DraftKindAidellyPublicPostsApi)
]
