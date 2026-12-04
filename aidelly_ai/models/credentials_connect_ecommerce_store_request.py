from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CredentialsConnectEcommerceStoreRequest(SdkBaseModel):
    """Legacy Shopify, Etsy, or Wix credentials."""

    access_token: str = Field(alias="accessToken")


class CredentialsConnectEcommerceStoreRequestDict(TypedDict):
    access_token: str
