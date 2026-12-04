from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

ListBrainDocumentsErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _ListBrainDocumentsError:
    def map(self, status_code: int, content: bytes) -> ListBrainDocumentsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


list_brain_documents_error_mapper: Final[ErrorMapper[ListBrainDocumentsErrorBody]] = _ListBrainDocumentsError()
