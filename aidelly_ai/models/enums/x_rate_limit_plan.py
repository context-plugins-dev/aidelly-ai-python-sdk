from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XRateLimitPlan(str, Enum):
    LAUNCH = "launch"
    SCALE = "scale"
    AGENCY = "agency"
    FALLBACK = "fallback"

    __str__ = str.__str__


XRateLimitPlanOrStr: TypeAlias = Annotated[XRateLimitPlan | str, open_enum_validator(XRateLimitPlan)]
