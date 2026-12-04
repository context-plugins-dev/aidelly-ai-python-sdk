from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CadenceReportLinksRequest(str, Enum):
    """Required for live mode; update frequency"""

    WEEKLY = "weekly"
    MONTHLY = "monthly"

    __str__ = str.__str__


CadenceReportLinksRequestOrStr: TypeAlias = Annotated[
    CadenceReportLinksRequest | str, open_enum_validator(CadenceReportLinksRequest)
]
