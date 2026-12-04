from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PostStatus(str, Enum):
    SCHEDULED = "scheduled"
    PENDING = "pending"
    PROCESSING = "processing"
    RETRY = "retry"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELED = "canceled"

    __str__ = str.__str__


PostStatusOrStr: TypeAlias = Annotated[PostStatus | str, open_enum_validator(PostStatus)]
