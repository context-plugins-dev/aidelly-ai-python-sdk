from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleWorkspacesInvitationsRequest(str, Enum):
    ADMIN = "admin"
    MEMBER = "member"
    CLIENT = "client"

    __str__ = str.__str__


RoleWorkspacesInvitationsRequestOrStr: TypeAlias = Annotated[
    RoleWorkspacesInvitationsRequest | str, open_enum_validator(RoleWorkspacesInvitationsRequest)
]
