from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

DeleteBrainDocumentErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _DeleteBrainDocumentError:
    def map(self, status_code: int, content: bytes) -> DeleteBrainDocumentErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case 409 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_brain_document_error_mapper: Final[ErrorMapper[DeleteBrainDocumentErrorBody]] = _DeleteBrainDocumentError()
