from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_comment_list_envelope import DataCommentListEnvelope, DataCommentListEnvelopeDict


class CommentListEnvelope(SdkBaseModel):
    success: Literal[True] = True
    request_id: UUID
    data: Optional[DataCommentListEnvelope] = UNSET


class CommentListEnvelopeDict(TypedDict):
    success: Literal[True]
    request_id: UUID
    data: NotRequired[DataCommentListEnvelopeDict]
