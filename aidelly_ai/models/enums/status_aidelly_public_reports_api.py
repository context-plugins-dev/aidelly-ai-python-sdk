from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAidellyPublicReportsApi(str, Enum):
    """Generation status (API-created reports are ready)"""

    DRAFT = "draft"
    QUEUED = "queued"
    GENERATING = "generating"
    READY = "ready"
    FAILED = "failed"

    __str__ = str.__str__


StatusAidellyPublicReportsApiOrStr: TypeAlias = Annotated[
    StatusAidellyPublicReportsApi | str, open_enum_validator(StatusAidellyPublicReportsApi)
]
