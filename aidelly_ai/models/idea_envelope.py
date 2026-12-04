from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_aidelly_public_ideas_api import DataAidellyPublicIdeasApi, DataAidellyPublicIdeasApiDict


class IdeaEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: DataAidellyPublicIdeasApi


class IdeaEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: DataAidellyPublicIdeasApiDict
