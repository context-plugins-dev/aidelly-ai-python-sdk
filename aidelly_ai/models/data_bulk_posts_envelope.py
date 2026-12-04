from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result import Result, ResultDict


class DataBulkPostsEnvelope(SdkBaseModel):
    created_count: int
    """Number of posts accepted."""

    failed_count: int
    """Number of posts rejected. Non-zero implies HTTP 207."""

    results: list[Result]
    """One entry per input post, in request order. Zip against the request array by ``index``."""


class DataBulkPostsEnvelopeDict(TypedDict):
    created_count: int
    failed_count: int
    results: list[ResultDict]
