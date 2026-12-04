from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

AddBrainDocumentErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _AddBrainDocumentError:
    def map(self, status_code: int, content: bytes) -> AddBrainDocumentErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[ErrorEnvelope](content)
            case 409 | 413 | 415 | 422 | 429 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_brain_document_error_mapper: Final[ErrorMapper[AddBrainDocumentErrorBody]] = _AddBrainDocumentError()
