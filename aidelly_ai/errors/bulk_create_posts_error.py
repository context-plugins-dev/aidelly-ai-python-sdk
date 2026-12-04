from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope_aidelly_public_posts_api import ErrorEnvelopeAidellyPublicPostsApi

BulkCreatePostsErrorBody: TypeAlias = ErrorEnvelopeAidellyPublicPostsApi | RawError


@dataclass(frozen=True, slots=True)
class _BulkCreatePostsError:
    def map(self, status_code: int, content: bytes) -> BulkCreatePostsErrorBody:
        match status_code:
            case 400 | 429:
                return decode_json[ErrorEnvelopeAidellyPublicPostsApi](content)
            case _:
                return RawError(status_code, content)


bulk_create_posts_error_mapper: Final[ErrorMapper[BulkCreatePostsErrorBody]] = _BulkCreatePostsError()
