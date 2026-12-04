from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SidebarLogoMode(str, Enum):
    """Sidebar rendering mode for logo."""

    MARK_TEXT = "mark_text"
    FULL_LOGO = "full_logo"

    __str__ = str.__str__


SidebarLogoModeOrStr: TypeAlias = Annotated[SidebarLogoMode | str, open_enum_validator(SidebarLogoMode)]
