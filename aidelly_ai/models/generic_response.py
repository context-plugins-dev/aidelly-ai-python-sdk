from __future__ import annotations

from typing import Any, Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GenericResponse(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: dict[str, Any]


class GenericResponseDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: dict[str, Any]
