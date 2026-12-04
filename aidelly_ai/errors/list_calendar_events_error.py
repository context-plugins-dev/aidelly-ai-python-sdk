from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

ListCalendarEventsErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _ListCalendarEventsError:
    def map(self, status_code: int, content: bytes) -> ListCalendarEventsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


list_calendar_events_error_mapper: Final[ErrorMapper[ListCalendarEventsErrorBody]] = _ListCalendarEventsError()
