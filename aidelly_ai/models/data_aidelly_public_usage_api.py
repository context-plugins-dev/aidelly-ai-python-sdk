from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ai_credit_balance import AiCreditBalance, AiCreditBalanceDict


class DataAidellyPublicUsageApi(SdkBaseModel):
    balance: Optional[AiCreditBalance] = UNSET


class DataAidellyPublicUsageApiDict(TypedDict):
    balance: NotRequired[AiCreditBalanceDict]
