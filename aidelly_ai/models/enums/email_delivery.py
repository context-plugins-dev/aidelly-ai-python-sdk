from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmailDelivery(str, Enum):
    QUEUED = "queued"
    SKIPPED = "skipped"

    __str__ = str.__str__


EmailDeliveryOrStr: TypeAlias = Annotated[EmailDelivery | str, open_enum_validator(EmailDelivery)]
