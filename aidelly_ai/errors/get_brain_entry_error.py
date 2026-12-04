from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

GetBrainEntryErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _GetBrainEntryError:
    def map(self, status_code: int, content: bytes) -> GetBrainEntryErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


get_brain_entry_error_mapper: Final[ErrorMapper[GetBrainEntryErrorBody]] = _GetBrainEntryError()
