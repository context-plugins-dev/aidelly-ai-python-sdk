from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EcommerceProvider(str, Enum):
    SHOPIFY = "shopify"
    WOOCOMMERCE = "woocommerce"
    ETSY = "etsy"
    WIX = "wix"

    __str__ = str.__str__


EcommerceProviderOrStr: TypeAlias = Annotated[EcommerceProvider | str, open_enum_validator(EcommerceProvider)]
