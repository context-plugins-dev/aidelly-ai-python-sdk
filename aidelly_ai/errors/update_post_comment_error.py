from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope_aidelly_public_posts_api import ErrorEnvelopeAidellyPublicPostsApi

UpdatePostCommentErrorBody: TypeAlias = ErrorEnvelopeAidellyPublicPostsApi | RawError


@dataclass(frozen=True, slots=True)
class _UpdatePostCommentError:
    def map(self, status_code: int, content: bytes) -> UpdatePostCommentErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429 | 500:
                return decode_json[ErrorEnvelopeAidellyPublicPostsApi](content)
            case _:
                return RawError(status_code, content)


update_post_comment_error_mapper: Final[ErrorMapper[UpdatePostCommentErrorBody]] = _UpdatePostCommentError()
