from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountType(str, Enum):
    """- ``personal`` — personal user account (LinkedIn personal, TikTok, Twitter, YouTube, Bluesky, Threads, Pinterest)
    - ``page`` — Facebook Page
    - ``business`` — Instagram Business account
    - ``company`` — LinkedIn Company page
    - ``organization`` — Reserved for legacy LinkedIn organizations
    - ``location`` — Google Business Profile location"""

    PERSONAL = "personal"
    PAGE = "page"
    BUSINESS = "business"
    COMPANY = "company"
    ORGANIZATION = "organization"
    LOCATION = "location"

    __str__ = str.__str__


AccountTypeOrStr: TypeAlias = Annotated[AccountType | str, open_enum_validator(AccountType)]
