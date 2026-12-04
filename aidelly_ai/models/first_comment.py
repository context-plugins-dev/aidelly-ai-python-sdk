from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delay_minutes import DelayMinutesOrInt


class FirstComment(SdkBaseModel):
    """Auto-posts a comment on the published post. Honored on platforms whose ``capabilities.firstComment`` is true
    (Facebook, Instagram, LinkedIn, YouTube, X, Bluesky, Threads)."""

    model_config = ConfigDict(extra="forbid")

    text: str
    """Global comment text. Default for every capable platform."""

    overrides: Optional[dict[str, str]] = UNSET
    """Per-platform override (``{ instagram: "...", facebook: "..." }``). Falls back to ``text`` when missing or
    empty."""

    delay_minutes: Optional[DelayMinutesOrInt] = UNSET
    """Minutes to wait after the main publish before posting the comment. Fully honored on scheduled posts (Inngest
    sleep); best-effort on immediate publishes."""


class FirstCommentDict(TypedDict):
    text: str
    overrides: NotRequired[dict[str, str]]
    delay_minutes: NotRequired[DelayMinutesOrInt]
