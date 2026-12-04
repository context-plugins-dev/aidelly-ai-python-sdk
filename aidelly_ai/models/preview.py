from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .derived_post import DerivedPost, DerivedPostDict


class Preview(SdkBaseModel):
    source_post: Optional[dict[str, Any]] = Field(default=UNSET, alias="sourcePost")
    derived_posts: Optional[list[DerivedPost]] = Field(default=UNSET, alias="derivedPosts")


class PreviewDict(TypedDict):
    source_post: NotRequired[dict[str, Any]]
    derived_posts: NotRequired[list[DerivedPostDict]]
