from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

CreateClientReviewLinkErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _CreateClientReviewLinkError:
    def map(self, status_code: int, content: bytes) -> CreateClientReviewLinkErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


create_client_review_link_error_mapper: Final[
    ErrorMapper[CreateClientReviewLinkErrorBody]
] = _CreateClientReviewLinkError()
