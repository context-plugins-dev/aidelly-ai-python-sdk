from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.idea_origin import IdeaOriginOrStr


class CreateIdeaRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Optional human title for the idea card."""

    origin: Optional[IdeaOriginOrStr] = UNSET
    """How the idea was started."""

    seed_topic: Optional[str] = UNSET
    """Originating prompt or trending-topic seed text. When supplied without an ``initial_body``, this text seeds the
    idea's first entry."""

    initial_body: Optional[str] = UNSET
    """Optional starter text. Stored as the idea's first timeline entry so the editor opens with something to build
    on."""

    tags: Optional[list[str]] = UNSET


class CreateIdeaRequestDict(TypedDict):
    title: NotRequired[str]
    origin: NotRequired[IdeaOriginOrStr]
    seed_topic: NotRequired[str]
    initial_body: NotRequired[str]
    tags: NotRequired[list[str]]
