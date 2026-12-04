from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeAidellyPublicReportLinksApi(str, Enum):
    SNAPSHOT = "snapshot"
    LIVE = "live"

    __str__ = str.__str__


ModeAidellyPublicReportLinksApiOrStr: TypeAlias = Annotated[
    ModeAidellyPublicReportLinksApi | str, open_enum_validator(ModeAidellyPublicReportLinksApi)
]
