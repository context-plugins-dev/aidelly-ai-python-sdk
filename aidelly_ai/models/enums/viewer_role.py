from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViewerRole(str, Enum):
    OWNER = "owner"
    ADMIN = "admin"
    MEMBER = "member"

    __str__ = str.__str__


ViewerRoleOrStr: TypeAlias = Annotated[ViewerRole | str, open_enum_validator(ViewerRole)]
