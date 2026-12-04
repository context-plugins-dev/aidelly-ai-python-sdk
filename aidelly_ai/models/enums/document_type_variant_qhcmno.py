from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentTypeVariantQhcmno(str, Enum):
    BRAND_GUIDELINES = "brand_guidelines"
    LOGO = "logo"
    TEMPLATE = "template"
    PRESENTATION = "presentation"
    REPORT = "report"
    CONTRACT = "contract"
    MEDIA_KIT = "media_kit"
    STYLE_GUIDE = "style_guide"
    CONTENT_CALENDAR = "content_calendar"
    OTHER = "other"

    __str__ = str.__str__


DocumentTypeVariantQhcmnoOrStr: TypeAlias = Annotated[
    DocumentTypeVariantQhcmno | str, open_enum_validator(DocumentTypeVariantQhcmno)
]
