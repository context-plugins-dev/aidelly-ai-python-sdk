from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BrainEntriesArchiveRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    archived: bool
    """true archives the entry; false restores it."""


class BrainEntriesArchiveRequestDict(TypedDict):
    archived: bool
