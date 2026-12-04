from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error import Error, ErrorDict


class ErrorEnvelopeError(SdkBaseModel):
    success: Literal[False] = False
    request_id: UUID
    error: Error


class ErrorEnvelopeErrorDict(TypedDict):
    success: Literal[False]
    request_id: UUID
    error: ErrorDict
