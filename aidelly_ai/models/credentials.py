from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Credentials(SdkBaseModel):
    """Current Shopify Dev Dashboard app credentials."""

    client_id: str = Field(alias="clientId")
    client_secret: str = Field(alias="clientSecret")


class CredentialsDict(TypedDict):
    client_id: str
    client_secret: str
