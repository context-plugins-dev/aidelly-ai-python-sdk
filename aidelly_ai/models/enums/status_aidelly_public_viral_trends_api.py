from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAidellyPublicViralTrendsApi(str, Enum):
    NEW = "new"
    SAVED = "saved"
    CURATED = "curated"
    DISMISSED = "dismissed"
    ACTIVE = "active"

    __str__ = str.__str__


StatusAidellyPublicViralTrendsApiOrStr: TypeAlias = Annotated[
    StatusAidellyPublicViralTrendsApi | str, open_enum_validator(StatusAidellyPublicViralTrendsApi)
]
