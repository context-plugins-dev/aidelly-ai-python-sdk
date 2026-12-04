from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_comment_envelope import DataCommentEnvelope, DataCommentEnvelopeDict


class CommentEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataCommentEnvelope] = UNSET


class CommentEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataCommentEnvelopeDict]
