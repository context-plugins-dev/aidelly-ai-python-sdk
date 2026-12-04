from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CadenceReportsSchedulesRequest(str, Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    BIWEEKLY = "biweekly"
    MONTHLY = "monthly"

    __str__ = str.__str__


CadenceReportsSchedulesRequestOrStr: TypeAlias = Annotated[
    CadenceReportsSchedulesRequest | str, open_enum_validator(CadenceReportsSchedulesRequest)
]
