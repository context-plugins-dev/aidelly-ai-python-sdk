from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .idea_card import IdeaCard, IdeaCardDict


class DataIdeaListEnvelope(SdkBaseModel):
    ideas: list[IdeaCard]


class DataIdeaListEnvelopeDict(TypedDict):
    ideas: list[IdeaCardDict]
