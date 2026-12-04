from __future__ import annotations

from typing import Annotated, Any, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..plan_limit_error_details import PlanLimitErrorDetails, PlanLimitErrorDetailsDict

Details: TypeAlias = Annotated[PlanLimitErrorDetails | dict[str, Any] | Unknown, Field(union_mode="left_to_right")]
"""Machine-readable error details object. Plan/feature gates use PlanLimitErrorDetails."""

DetailsDict: TypeAlias = PlanLimitErrorDetailsDict | dict[str, Any]
