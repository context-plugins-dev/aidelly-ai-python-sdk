from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CampaignDurationDays(int, Enum):
    VALUE_7 = 7
    VALUE_14 = 14
    VALUE_21 = 21
    VALUE_30 = 30

    __str__ = str.__str__


CampaignDurationDaysOrInt: TypeAlias = Annotated[CampaignDurationDays | int, open_enum_validator(CampaignDurationDays)]
