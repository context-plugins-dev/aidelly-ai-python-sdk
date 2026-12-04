from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DraftKindDraftsRequestUpdateDraft(str, Enum):
    """Draft composition type."""

    POST = "post"
    THREAD = "thread"

    __str__ = str.__str__


DraftKindDraftsRequestUpdateDraftOrStr: TypeAlias = Annotated[
    DraftKindDraftsRequestUpdateDraft | str, open_enum_validator(DraftKindDraftsRequestUpdateDraft)
]
