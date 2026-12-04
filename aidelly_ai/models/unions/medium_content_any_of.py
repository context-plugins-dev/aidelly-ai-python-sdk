from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..medium import Medium, MediumDict
from ..medium_content import MediumContent, MediumContentDict
from ..medium_content_with_optional_read_url import (
    MediumContentWithOptionalReadUrl,
    MediumContentWithOptionalReadUrlDict,
)

MediumContentAnyOf: TypeAlias = Annotated[
    Medium | MediumContent | MediumContentWithOptionalReadUrl | Unknown, Field(union_mode="left_to_right")
]

MediumContentAnyOfDict: TypeAlias = MediumDict | MediumContentDict | MediumContentWithOptionalReadUrlDict
