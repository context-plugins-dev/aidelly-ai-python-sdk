from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..credentials import Credentials, CredentialsDict
from ..credentials_connect_ecommerce_store_request import (
    CredentialsConnectEcommerceStoreRequest,
    CredentialsConnectEcommerceStoreRequestDict,
)
from ..credentials_connect_ecommerce_store_request_with_consumer_key import (
    CredentialsConnectEcommerceStoreRequestWithConsumerKey,
    CredentialsConnectEcommerceStoreRequestWithConsumerKeyDict,
)

CredentialsConnectEcommerceStoreRequestOneOf: TypeAlias = Annotated[
    (
        Credentials
        | CredentialsConnectEcommerceStoreRequestWithConsumerKey
        | CredentialsConnectEcommerceStoreRequest
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

CredentialsConnectEcommerceStoreRequestOneOfDict: TypeAlias = (
    CredentialsDict
    | CredentialsConnectEcommerceStoreRequestWithConsumerKeyDict
    | CredentialsConnectEcommerceStoreRequestDict
)
