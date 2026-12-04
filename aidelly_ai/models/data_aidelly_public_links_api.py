from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAidellyPublicLinksApi(SdkBaseModel):
    deleted: Optional[bool] = UNSET
    link_id: Optional[UUID] = UNSET


class DataAidellyPublicLinksApiDict(TypedDict):
    deleted: NotRequired[bool]
    link_id: NotRequired[UUID]
