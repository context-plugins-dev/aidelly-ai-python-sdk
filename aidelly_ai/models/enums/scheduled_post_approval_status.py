from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScheduledPostApprovalStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

    __str__ = str.__str__


ScheduledPostApprovalStatusOrStr: TypeAlias = Annotated[
    ScheduledPostApprovalStatus | str, open_enum_validator(ScheduledPostApprovalStatus)
]
