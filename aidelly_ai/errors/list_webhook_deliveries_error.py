from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

ListWebhookDeliveriesErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _ListWebhookDeliveriesError:
    def map(self, status_code: int, content: bytes) -> ListWebhookDeliveriesErrorBody:
        match status_code:
            case 404 | 429:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


list_webhook_deliveries_error_mapper: Final[ErrorMapper[ListWebhookDeliveriesErrorBody]] = _ListWebhookDeliveriesError()
