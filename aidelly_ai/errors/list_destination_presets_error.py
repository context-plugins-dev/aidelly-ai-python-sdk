from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

ListDestinationPresetsErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _ListDestinationPresetsError:
    def map(self, status_code: int, content: bytes) -> ListDestinationPresetsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


list_destination_presets_error_mapper: Final[
    ErrorMapper[ListDestinationPresetsErrorBody]
] = _ListDestinationPresetsError()
