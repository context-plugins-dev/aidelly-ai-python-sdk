from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

CreateDestinationPresetErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _CreateDestinationPresetError:
    def map(self, status_code: int, content: bytes) -> CreateDestinationPresetErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 422 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


create_destination_preset_error_mapper: Final[
    ErrorMapper[CreateDestinationPresetErrorBody]
] = _CreateDestinationPresetError()
