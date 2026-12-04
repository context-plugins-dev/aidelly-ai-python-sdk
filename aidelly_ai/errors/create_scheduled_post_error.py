from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

CreateScheduledPostErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _CreateScheduledPostError:
    def map(self, status_code: int, content: bytes) -> CreateScheduledPostErrorBody:
        match status_code:
            case 400 | 422:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


create_scheduled_post_error_mapper: Final[ErrorMapper[CreateScheduledPostErrorBody]] = _CreateScheduledPostError()
