from __future__ import annotations

from typing import Any

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .part import Part, PartDict


class Thread(SdkBaseModel):
    """Native thread composition. Honored on platforms whose ``capabilities.thread`` is true (X, Bluesky, Threads). Each
    part publishes as a reply chained off the previous one. ``parts[0]`` is the root post and shares text with
    ``content.text``."""

    model_config = ConfigDict(extra="forbid")

    parts: list[Part]
    overrides: Optional[dict[str, Any]] = UNSET
    """Per-platform override (``{ twitter: [...], bluesky: [...] }``). Falls back to ``parts`` when missing."""


class ThreadDict(TypedDict):
    parts: list[PartDict]
    overrides: NotRequired[dict[str, Any]]
