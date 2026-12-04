from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RepurposeJobStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    READY = "ready"
    FAILED = "failed"

    __str__ = str.__str__


RepurposeJobStatusOrStr: TypeAlias = Annotated[RepurposeJobStatus | str, open_enum_validator(RepurposeJobStatus)]
