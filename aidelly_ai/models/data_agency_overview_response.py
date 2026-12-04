from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .totals import Totals, TotalsDict
from .workspace_data import WorkspaceData, WorkspaceDataDict


class DataAgencyOverviewResponse(SdkBaseModel):
    timezone: Optional[str] = UNSET
    """IANA timezone the day window was computed in."""

    day_start: Optional[RFC3339DateTime] = UNSET
    day_end: Optional[RFC3339DateTime] = UNSET
    totals: Optional[Totals] = UNSET
    """Sums across all returned workspaces."""

    workspaces: Optional[list[WorkspaceData]] = UNSET


class DataAgencyOverviewResponseDict(TypedDict):
    timezone: NotRequired[str]
    day_start: NotRequired[RFC3339DateTime]
    day_end: NotRequired[RFC3339DateTime]
    totals: NotRequired[TotalsDict]
    workspaces: NotRequired[list[WorkspaceDataDict]]
