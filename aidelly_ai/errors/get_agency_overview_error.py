from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

GetAgencyOverviewErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _GetAgencyOverviewError:
    def map(self, status_code: int, content: bytes) -> GetAgencyOverviewErrorBody:
        match status_code:
            case 401 | 403 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


get_agency_overview_error_mapper: Final[ErrorMapper[GetAgencyOverviewErrorBody]] = _GetAgencyOverviewError()
