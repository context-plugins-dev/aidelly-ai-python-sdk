from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data import Data, DataDict


class AccountsEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[Data] = UNSET


class AccountsEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataDict]
