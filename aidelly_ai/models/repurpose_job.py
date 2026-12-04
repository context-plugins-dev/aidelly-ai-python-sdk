from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.repurpose_job_status import RepurposeJobStatusOrStr
from .enums.repurpose_medium import RepurposeMediumOrStr
from .enums.repurpose_source_type import RepurposeSourceTypeOrStr


class RepurposeJob(SdkBaseModel):
    id: UUID
    source_type: RepurposeSourceTypeOrStr
    source_ref: OptionalNullable[str] = UNSET
    source_title: OptionalNullable[str] = UNSET
    source_text: OptionalNullable[str] = UNSET
    """Only present on single-job GET responses."""

    source_brief: OptionalNullable[str] = UNSET
    """Only present on single-job GET responses."""

    medium: RepurposeMediumOrStr
    shape: str
    output: OptionalNullable[Any] = UNSET
    """Generated output payload (shape depends on medium/shape rule)."""

    status: RepurposeJobStatusOrStr
    estimated_credits: OptionalNullable[int] = UNSET
    charged_credits: OptionalNullable[int] = UNSET
    error: OptionalNullable[str] = UNSET
    created_at: RFC3339DateTime
    updated_at: Optional[RFC3339DateTime] = UNSET


class RepurposeJobDict(TypedDict):
    id: UUID
    source_type: RepurposeSourceTypeOrStr
    source_ref: NotRequired[str | None]
    source_title: NotRequired[str | None]
    source_text: NotRequired[str | None]
    source_brief: NotRequired[str | None]
    medium: RepurposeMediumOrStr
    shape: str
    output: NotRequired[Any | None]
    status: RepurposeJobStatusOrStr
    estimated_credits: NotRequired[int | None]
    charged_credits: NotRequired[int | None]
    error: NotRequired[str | None]
    created_at: RFC3339DateTime
    updated_at: NotRequired[RFC3339DateTime]
