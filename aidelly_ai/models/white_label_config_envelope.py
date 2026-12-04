from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .white_label_config import WhiteLabelConfig, WhiteLabelConfigDict


class WhiteLabelConfigEnvelope(SdkBaseModel):
    success: Literal[True] = True
    data: WhiteLabelConfig
    request_id: UUID


class WhiteLabelConfigEnvelopeDict(TypedDict):
    success: Literal[True]
    data: WhiteLabelConfigDict
    request_id: UUID
