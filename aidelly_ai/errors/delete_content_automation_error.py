from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

DeleteContentAutomationErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _DeleteContentAutomationError:
    def map(self, status_code: int, content: bytes) -> DeleteContentAutomationErrorBody:
        match status_code:
            case 401 | 403 | 404 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


delete_content_automation_error_mapper: Final[
    ErrorMapper[DeleteContentAutomationErrorBody]
] = _DeleteContentAutomationError()
