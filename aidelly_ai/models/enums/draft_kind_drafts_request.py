from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DraftKindDraftsRequest(str, Enum):
    """Draft composition type (default "post")."""

    POST = "post"
    THREAD = "thread"

    __str__ = str.__str__


DraftKindDraftsRequestOrStr: TypeAlias = Annotated[
    DraftKindDraftsRequest | str, open_enum_validator(DraftKindDraftsRequest)
]
