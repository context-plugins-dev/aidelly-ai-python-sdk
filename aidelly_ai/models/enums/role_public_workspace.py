from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RolePublicWorkspace(str, Enum):
    """Caller's role in this workspace. ``owner`` is the billing owner; ``admin`` can manage members and approve posts;
    ``member`` can author posts but may require approval before they publish."""

    OWNER = "owner"
    ADMIN = "admin"
    MEMBER = "member"

    __str__ = str.__str__


RolePublicWorkspaceOrStr: TypeAlias = Annotated[RolePublicWorkspace | str, open_enum_validator(RolePublicWorkspace)]
