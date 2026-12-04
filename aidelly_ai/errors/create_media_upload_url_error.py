from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

CreateMediaUploadUrlErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _CreateMediaUploadUrlError:
    def map(self, status_code: int, content: bytes) -> CreateMediaUploadUrlErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


create_media_upload_url_error_mapper: Final[ErrorMapper[CreateMediaUploadUrlErrorBody]] = _CreateMediaUploadUrlError()
