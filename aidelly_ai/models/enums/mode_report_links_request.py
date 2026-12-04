from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeReportLinksRequest(str, Enum):
    """snapshot for static link, live for auto-updating"""

    SNAPSHOT = "snapshot"
    LIVE = "live"

    __str__ = str.__str__


ModeReportLinksRequestOrStr: TypeAlias = Annotated[
    ModeReportLinksRequest | str, open_enum_validator(ModeReportLinksRequest)
]
