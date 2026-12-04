from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

GetEcommerceStoreErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _GetEcommerceStoreError:
    def map(self, status_code: int, content: bytes) -> GetEcommerceStoreErrorBody:
        match status_code:
            case 404:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


get_ecommerce_store_error_mapper: Final[ErrorMapper[GetEcommerceStoreErrorBody]] = _GetEcommerceStoreError()
