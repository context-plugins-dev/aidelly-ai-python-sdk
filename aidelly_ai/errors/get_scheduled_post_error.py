from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

GetScheduledPostErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _GetScheduledPostError:
    def map(self, status_code: int, content: bytes) -> GetScheduledPostErrorBody:
        match status_code:
            case 404:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


get_scheduled_post_error_mapper: Final[ErrorMapper[GetScheduledPostErrorBody]] = _GetScheduledPostError()
