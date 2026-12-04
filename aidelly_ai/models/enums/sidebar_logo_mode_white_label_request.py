from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SidebarLogoModeWhiteLabelRequest(str, Enum):
    """Sidebar rendering mode — square mark+text or full logo image."""

    MARK_TEXT = "mark_text"
    FULL_LOGO = "full_logo"

    __str__ = str.__str__


SidebarLogoModeWhiteLabelRequestOrStr: TypeAlias = Annotated[
    SidebarLogoModeWhiteLabelRequest | str, open_enum_validator(SidebarLogoModeWhiteLabelRequest)
]
