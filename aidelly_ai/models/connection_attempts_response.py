from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_connection_attempts_response import DataConnectionAttemptsResponse, DataConnectionAttemptsResponseDict


class ConnectionAttemptsResponse(SdkBaseModel):
    success: bool
    request_id: UUID
    data: Optional[DataConnectionAttemptsResponse] = UNSET


class ConnectionAttemptsResponseDict(TypedDict):
    success: bool
    request_id: UUID
    data: NotRequired[DataConnectionAttemptsResponseDict]
