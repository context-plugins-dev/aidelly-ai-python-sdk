from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentTypeAidellyPublicQueuesApi(str, Enum):
    """Type of content being queued"""

    GENERATED_CONTENT = "generated_content"
    MEDIA_ITEM = "media_item"
    DRAFT = "draft"

    __str__ = str.__str__


ContentTypeAidellyPublicQueuesApiOrStr: TypeAlias = Annotated[
    ContentTypeAidellyPublicQueuesApi | str, open_enum_validator(ContentTypeAidellyPublicQueuesApi)
]
