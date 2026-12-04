from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.input_values import InputValues, InputValuesDict


class PromptsRunRequest(SdkBaseModel):
    input_values: dict[str, InputValues]
    """Key-value pairs for prompt template variables"""


class PromptsRunRequestDict(TypedDict):
    input_values: dict[str, InputValuesDict]
