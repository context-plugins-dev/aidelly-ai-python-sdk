from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformInboxAutomationsRequest(str, Enum):
    """Optional. Checked against the selected account rather than stored directly."""

    INSTAGRAM = "instagram"
    FACEBOOK = "facebook"

    __str__ = str.__str__


PlatformInboxAutomationsRequestOrStr: TypeAlias = Annotated[
    PlatformInboxAutomationsRequest | str, open_enum_validator(PlatformInboxAutomationsRequest)
]
