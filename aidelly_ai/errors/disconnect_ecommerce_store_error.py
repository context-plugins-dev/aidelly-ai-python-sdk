from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

DisconnectEcommerceStoreErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _DisconnectEcommerceStoreError:
    def map(self, status_code: int, content: bytes) -> DisconnectEcommerceStoreErrorBody:
        match status_code:
            case 404:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


disconnect_ecommerce_store_error_mapper: Final[
    ErrorMapper[DisconnectEcommerceStoreErrorBody]
] = _DisconnectEcommerceStoreError()
