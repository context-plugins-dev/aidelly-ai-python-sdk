from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAidellyPublicWebhooksApi(SdkBaseModel):
    webhook: Optional[dict[str, Any]] = UNSET


class DataAidellyPublicWebhooksApiDict(TypedDict):
    webhook: NotRequired[dict[str, Any]]
