from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataEcommerceStoresSyncResponse(SdkBaseModel):
    sync_job_id: Optional[UUID] = UNSET


class DataEcommerceStoresSyncResponseDict(TypedDict):
    sync_job_id: NotRequired[UUID]
