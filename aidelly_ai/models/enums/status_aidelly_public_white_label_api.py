from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAidellyPublicWhiteLabelApi(str, Enum):
    """Domain verification status."""

    PENDING_DNS = "pending_dns"
    VERIFYING = "verifying"
    VERIFIED = "verified"
    LIVE = "live"
    FAILED = "failed"

    __str__ = str.__str__


StatusAidellyPublicWhiteLabelApiOrStr: TypeAlias = Annotated[
    StatusAidellyPublicWhiteLabelApi | str, open_enum_validator(StatusAidellyPublicWhiteLabelApi)
]
