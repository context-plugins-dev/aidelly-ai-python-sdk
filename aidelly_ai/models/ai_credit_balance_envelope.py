from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_aidelly_public_usage_api import DataAidellyPublicUsageApi, DataAidellyPublicUsageApiDict


class AiCreditBalanceEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataAidellyPublicUsageApi] = UNSET


class AiCreditBalanceEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataAidellyPublicUsageApiDict]
