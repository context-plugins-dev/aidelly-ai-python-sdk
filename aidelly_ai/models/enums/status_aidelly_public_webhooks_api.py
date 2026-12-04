from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAidellyPublicWebhooksApi(str, Enum):
    PENDING = "pending"
    DELIVERED = "delivered"
    FAILED = "failed"
    DEAD_LETTER = "dead_letter"

    __str__ = str.__str__


StatusAidellyPublicWebhooksApiOrStr: TypeAlias = Annotated[
    StatusAidellyPublicWebhooksApi | str, open_enum_validator(StatusAidellyPublicWebhooksApi)
]
