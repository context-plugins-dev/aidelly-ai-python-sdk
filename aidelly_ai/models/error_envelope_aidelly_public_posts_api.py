from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_with_details import ErrorWithDetails, ErrorWithDetailsDict


class ErrorEnvelopeAidellyPublicPostsApi(SdkBaseModel):
    success: Literal[False] = False
    request_id: UUID
    error: ErrorWithDetails


class ErrorEnvelopeAidellyPublicPostsApiDict(TypedDict):
    success: Literal[False]
    request_id: UUID
    error: ErrorWithDetailsDict
