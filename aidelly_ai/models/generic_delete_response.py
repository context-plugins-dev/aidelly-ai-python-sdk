from __future__ import annotations

from typing import Any, Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenericDeleteResponse(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[dict[str, Any]] = UNSET
    """Empty object for delete responses"""


class GenericDeleteResponseDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[dict[str, Any]]
