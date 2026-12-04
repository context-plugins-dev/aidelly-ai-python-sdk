from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAidellyPublicPostApprovalsApi(str, Enum):
    APPROVE = "approve"
    REJECT = "reject"
    RETURN_TO_DRAFT = "return_to_draft"
    COMMENT = "comment"

    __str__ = str.__str__


ActionAidellyPublicPostApprovalsApiOrStr: TypeAlias = Annotated[
    ActionAidellyPublicPostApprovalsApi | str, open_enum_validator(ActionAidellyPublicPostApprovalsApi)
]
