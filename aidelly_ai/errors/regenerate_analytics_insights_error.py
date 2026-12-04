from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

RegenerateAnalyticsInsightsErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _RegenerateAnalyticsInsightsError:
    def map(self, status_code: int, content: bytes) -> RegenerateAnalyticsInsightsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


regenerate_analytics_insights_error_mapper: Final[
    ErrorMapper[RegenerateAnalyticsInsightsErrorBody]
] = _RegenerateAnalyticsInsightsError()
