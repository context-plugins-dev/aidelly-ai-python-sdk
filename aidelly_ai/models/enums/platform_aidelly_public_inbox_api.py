from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformAidellyPublicInboxApi(str, Enum):
    """Optional. Derived from the selected account when omitted."""

    INSTAGRAM = "instagram"
    FACEBOOK = "facebook"

    __str__ = str.__str__


PlatformAidellyPublicInboxApiOrStr: TypeAlias = Annotated[
    PlatformAidellyPublicInboxApi | str, open_enum_validator(PlatformAidellyPublicInboxApi)
]
