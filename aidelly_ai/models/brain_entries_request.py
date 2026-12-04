from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.scope_brain_entries_request import ScopeBrainEntriesRequest, ScopeBrainEntriesRequestOrStr
from .enums.type import TypeOrStr


class BrainEntriesRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    type_: TypeOrStr = Field(alias="type")
    title: str
    content: str
    tags: Optional[list[str]] = UNSET
    platforms: Optional[list[str]] = UNSET
    importance: Optional[int] = UNSET
    pinned: Optional[bool] = UNSET
    """Pin the entry. Not supported for scope=agency (400 BRAIN_AGENCY_PIN_UNSUPPORTED); pin agency entries in the Brain
    page."""

    valid_until: Optional[RFC3339DateTime] = UNSET
    scope: ScopeBrainEntriesRequestOrStr = ScopeBrainEntriesRequest.WORKSPACE
    """Target Brain. workspace (default) saves memory-backed knowledge to the selected workspace. agency saves to the
    agency Brain shared with the agency's client workspaces; it needs the agency owner, or Agency Team staff with
    manage_agency_brain, on the Agency plan. Agency entries have no memory_id; use entry.id."""


class BrainEntriesRequestDict(TypedDict):
    type_: TypeOrStr
    title: str
    content: str
    tags: NotRequired[list[str]]
    platforms: NotRequired[list[str]]
    importance: NotRequired[int]
    pinned: NotRequired[bool]
    valid_until: NotRequired[RFC3339DateTime]
    scope: NotRequired[ScopeBrainEntriesRequestOrStr]
