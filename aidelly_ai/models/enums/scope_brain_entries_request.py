from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeBrainEntriesRequest(str, Enum):
    """Target Brain. workspace (default) saves memory-backed knowledge to the selected workspace. agency saves to the
    agency Brain shared with the agency's client workspaces; it needs the agency owner, or Agency Team staff with
    manage_agency_brain, on the Agency plan. Agency entries have no memory_id; use entry.id."""

    WORKSPACE = "workspace"
    AGENCY = "agency"

    __str__ = str.__str__


ScopeBrainEntriesRequestOrStr: TypeAlias = Annotated[
    ScopeBrainEntriesRequest | str, open_enum_validator(ScopeBrainEntriesRequest)
]
