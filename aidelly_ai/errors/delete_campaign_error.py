from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_envelope import ErrorEnvelope

DeleteCampaignErrorBody: TypeAlias = ErrorEnvelope | RawError


@dataclass(frozen=True, slots=True)
class _DeleteCampaignError:
    def map(self, status_code: int, content: bytes) -> DeleteCampaignErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429 | 500:
                return decode_json[ErrorEnvelope](content)
            case _:
                return RawError(status_code, content)


delete_campaign_error_mapper: Final[ErrorMapper[DeleteCampaignErrorBody]] = _DeleteCampaignError()
