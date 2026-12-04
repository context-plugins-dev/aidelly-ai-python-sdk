from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RepurposeSourceType(str, Enum):
    URL = "url"
    YOUTUBE = "youtube"
    PDF = "pdf"
    AIDELLY_DRAFT = "aidelly_draft"
    AIDELLY_SCHEDULED = "aidelly_scheduled"
    RAW_TEXT = "raw_text"

    __str__ = str.__str__


RepurposeSourceTypeOrStr: TypeAlias = Annotated[RepurposeSourceType | str, open_enum_validator(RepurposeSourceType)]
