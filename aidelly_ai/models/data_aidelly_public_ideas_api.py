from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .idea import Idea, IdeaDict


class DataAidellyPublicIdeasApi(SdkBaseModel):
    idea: Idea


class DataAidellyPublicIdeasApiDict(TypedDict):
    idea: IdeaDict
