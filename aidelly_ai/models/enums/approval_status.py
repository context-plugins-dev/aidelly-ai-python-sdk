from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalStatus(str, Enum):
    """Set when Team Approvals holds or records a decision on the post."""

    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

    __str__ = str.__str__


ApprovalStatusOrStr: TypeAlias = Annotated[ApprovalStatus | str, open_enum_validator(ApprovalStatus)]
