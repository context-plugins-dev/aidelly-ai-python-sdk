from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

InputValues: TypeAlias = Annotated[str | bool | list[str] | Unknown, Field(union_mode="left_to_right")]

InputValuesDict: TypeAlias = str | bool | list[str]
