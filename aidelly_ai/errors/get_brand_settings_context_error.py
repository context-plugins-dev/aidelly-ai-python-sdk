from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

GetBrandSettingsContextErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _GetBrandSettingsContextError:
    def map(self, status_code: int, content: bytes) -> GetBrandSettingsContextErrorBody:
        match status_code:
            case 401 | 403 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


get_brand_settings_context_error_mapper: Final[
    ErrorMapper[GetBrandSettingsContextErrorBody]
] = _GetBrandSettingsContextError()
