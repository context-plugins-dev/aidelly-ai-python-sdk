from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.ecommerce_provider import EcommerceProviderOrStr
from .unions.credentials_connect_ecommerce_store_request_one_of import (
    CredentialsConnectEcommerceStoreRequestOneOf,
    CredentialsConnectEcommerceStoreRequestOneOfDict,
)


class ConnectEcommerceStoreRequest(SdkBaseModel):
    provider: EcommerceProviderOrStr
    shop_domain: str = Field(alias="shopDomain")
    credentials: CredentialsConnectEcommerceStoreRequestOneOf


class ConnectEcommerceStoreRequestDict(TypedDict):
    provider: EcommerceProviderOrStr
    shop_domain: str
    credentials: CredentialsConnectEcommerceStoreRequestOneOfDict
