from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.details import Details, DetailsDict


class ErrorWithDetails(SdkBaseModel):
    code: str
    message: str
    details: Optional[Details] = UNSET
    """Machine-readable error details object. Plan/feature gates use PlanLimitErrorDetails."""


class ErrorWithDetailsDict(TypedDict):
    code: str
    message: str
    details: NotRequired[DetailsDict]
