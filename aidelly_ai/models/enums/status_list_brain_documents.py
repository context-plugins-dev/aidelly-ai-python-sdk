from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListBrainDocuments(str, Enum):
    """Text extraction status."""

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

    __str__ = str.__str__


StatusListBrainDocumentsOrStr: TypeAlias = Annotated[
    StatusListBrainDocuments | str, open_enum_validator(StatusListBrainDocuments)
]
