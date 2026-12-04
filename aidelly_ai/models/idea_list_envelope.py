from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_idea_list_envelope import DataIdeaListEnvelope, DataIdeaListEnvelopeDict


class IdeaListEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: DataIdeaListEnvelope


class IdeaListEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: DataIdeaListEnvelopeDict
