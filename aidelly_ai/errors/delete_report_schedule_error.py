from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

DeleteReportScheduleErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _DeleteReportScheduleError:
    def map(self, status_code: int, content: bytes) -> DeleteReportScheduleErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


delete_report_schedule_error_mapper: Final[ErrorMapper[DeleteReportScheduleErrorBody]] = _DeleteReportScheduleError()
