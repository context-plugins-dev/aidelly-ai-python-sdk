from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnvelopeBase(SdkBaseModel):
    success: bool
    request_id: UUID


class EnvelopeBaseDict(TypedDict):
    success: bool
    request_id: UUID
