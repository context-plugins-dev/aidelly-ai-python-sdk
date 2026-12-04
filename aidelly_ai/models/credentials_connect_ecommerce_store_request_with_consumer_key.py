from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CredentialsConnectEcommerceStoreRequestWithConsumerKey(SdkBaseModel):
    """WooCommerce REST API credentials."""

    consumer_key: str = Field(alias="consumerKey")
    consumer_secret: str = Field(alias="consumerSecret")


class CredentialsConnectEcommerceStoreRequestWithConsumerKeyDict(TypedDict):
    consumer_key: str
    consumer_secret: str
