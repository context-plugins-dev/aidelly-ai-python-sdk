from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Purpose(str, Enum):
    CAPTION = "caption"
    REWRITE = "rewrite"
    ADAPT = "adapt"
    REPURPOSE = "repurpose"
    THREAD = "thread"
    COMMENT = "comment"
    HASHTAGS = "hashtags"
    CHAT = "chat"
    DM_REPLY = "dm_reply"
    IDEA = "idea"
    BULK_FILL = "bulk_fill"
    QC = "qc"
    MCP = "mcp"
    GENERIC = "generic"

    __str__ = str.__str__


PurposeOrStr: TypeAlias = Annotated[Purpose | str, open_enum_validator(Purpose)]
