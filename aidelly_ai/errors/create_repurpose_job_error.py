from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

CreateRepurposeJobErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _CreateRepurposeJobError:
    def map(self, status_code: int, content: bytes) -> CreateRepurposeJobErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 429 | 500 | 502:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


create_repurpose_job_error_mapper: Final[ErrorMapper[CreateRepurposeJobErrorBody]] = _CreateRepurposeJobError()
