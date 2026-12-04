from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

CancelScheduledPostErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _CancelScheduledPostError:
    def map(self, status_code: int, content: bytes) -> CancelScheduledPostErrorBody:
        match status_code:
            case 404:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


cancel_scheduled_post_error_mapper: Final[ErrorMapper[CancelScheduledPostErrorBody]] = _CancelScheduledPostError()
