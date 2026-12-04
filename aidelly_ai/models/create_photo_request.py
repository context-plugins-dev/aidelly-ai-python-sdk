from __future__ import annotations

from typing import Any, Literal
from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category import CategoryOrStr


class CreatePhotoRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    workspace_id: Optional[UUID] = UNSET
    """Workspace ID for this operation."""

    platform: Literal["google_business"] = "google_business"
    """Currently only google_business is supported."""

    account_id: Optional[str] = UNSET
    """For ``google_business``, the location resource name to upload to — either fully-qualified
    ``accounts/{accountId}/locations/{locationId}`` or the relative ``locations/{locationId}`` form. If omitted, the
    workspace's default location is used."""

    source_url: str
    """Public URL of the image to upload. Must be reachable by Google's servers. Use a ``read_url`` returned by ``POST
    /media/upload-url`` for files stored in Aidelly."""

    category: CategoryOrStr
    """Where the photo lands on the location's listing. ``PROFILE``, ``LOGO``, and ``COVER`` replace the existing
    identity photos; the rest append to the gallery."""

    description: Optional[str] = UNSET
    """Optional caption associated with the photo on Google's side."""

    metadata: Optional[dict[str, Any]] = UNSET


class CreatePhotoRequestDict(TypedDict):
    workspace_id: NotRequired[UUID]
    platform: Literal["google_business"]
    account_id: NotRequired[str]
    source_url: str
    category: CategoryOrStr
    description: NotRequired[str]
    metadata: NotRequired[dict[str, Any]]
