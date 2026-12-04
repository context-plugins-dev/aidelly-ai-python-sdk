from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CadenceAidellyPublicReportsApi(str, Enum):
    """Schedule frequency"""

    DAILY = "daily"
    WEEKLY = "weekly"
    BIWEEKLY = "biweekly"
    MONTHLY = "monthly"

    __str__ = str.__str__


CadenceAidellyPublicReportsApiOrStr: TypeAlias = Annotated[
    CadenceAidellyPublicReportsApi | str, open_enum_validator(CadenceAidellyPublicReportsApi)
]
