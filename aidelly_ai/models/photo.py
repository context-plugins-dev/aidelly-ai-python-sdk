from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Photo(SdkBaseModel):
    name: OptionalNullable[str] = UNSET
    """Platform-assigned media resource name (e.g. ``accounts/X/locations/Y/media/Z``)."""

    google_url: OptionalNullable[str] = UNSET
    """CDN URL Google serves the photo from."""

    source_url: OptionalNullable[str] = UNSET
    """The original public URL the photo was uploaded from."""

    platform: Optional[str] = UNSET
    location_name: Optional[str] = UNSET
    """Resolved location resource name the photo was attached to."""

    category: Optional[str] = UNSET


class PhotoDict(TypedDict):
    name: NotRequired[str | None]
    google_url: NotRequired[str | None]
    source_url: NotRequired[str | None]
    platform: NotRequired[str]
    location_name: NotRequired[str]
    category: NotRequired[str]
