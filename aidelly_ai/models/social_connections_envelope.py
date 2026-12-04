from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_connections_api import DataAidellyPublicConnectionsApi, DataAidellyPublicConnectionsApiDict


class SocialConnectionsEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataAidellyPublicConnectionsApi] = UNSET


class SocialConnectionsEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataAidellyPublicConnectionsApiDict]
