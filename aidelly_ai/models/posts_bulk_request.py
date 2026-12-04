from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .create_post_request import CreatePostRequest, CreatePostRequestDict


class PostsBulkRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    posts: list[CreatePostRequest]
    """Posts to create. Max 50 per request."""


class PostsBulkRequestDict(TypedDict):
    posts: list[CreatePostRequestDict]
