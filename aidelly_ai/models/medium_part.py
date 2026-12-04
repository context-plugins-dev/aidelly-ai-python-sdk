from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_medium import TypeMediumOrStr


class MediumPart(SdkBaseModel):
    url: Optional[str] = UNSET
    type_: Optional[TypeMediumOrStr] = Field(default=UNSET, alias="type")


class MediumPartDict(TypedDict):
    url: NotRequired[str]
    type_: NotRequired[TypeMediumOrStr]
