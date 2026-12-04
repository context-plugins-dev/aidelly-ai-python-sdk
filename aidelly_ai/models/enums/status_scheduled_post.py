from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusScheduledPost(str, Enum):
    SCHEDULED = "scheduled"
    PUBLISHING = "publishing"
    PUBLISHED = "published"
    FAILED = "failed"
    CANCELLED = "cancelled"
    PENDING_APPROVAL = "pending_approval"

    __str__ = str.__str__


StatusScheduledPostOrStr: TypeAlias = Annotated[StatusScheduledPost | str, open_enum_validator(StatusScheduledPost)]
