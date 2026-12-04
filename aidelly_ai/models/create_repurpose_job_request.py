from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.repurpose_medium import RepurposeMediumOrStr
from .enums.repurpose_source_type import RepurposeSourceTypeOrStr


class CreateRepurposeJobRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    source_type: RepurposeSourceTypeOrStr = Field(alias="sourceType")
    source_ref: Optional[str] = Field(default=UNSET, alias="sourceRef")
    """URL for ``url``/``youtube``, storage ref for ``pdf``, or row id for ``aidelly_draft`` / ``aidelly_scheduled``.
    Required unless ``sourceType`` is ``raw_text``."""

    source_text: Optional[str] = Field(default=UNSET, alias="sourceText")
    """Required when ``sourceType`` is ``raw_text``."""

    source_title: Optional[str] = Field(default=UNSET, alias="sourceTitle")
    medium: RepurposeMediumOrStr
    shape: str
    """Output shape ID — must be one of the valid shapes for the chosen ``medium`` (an invalid pair returns 400 listing
    the valid shapes): twitter: single_tweet | thread_3 | thread_5 | thread_10 | thread_script | long_form_article
    instagram: single_post | carousel_7 | reel_script linkedin: short_post | long_form_1500w | article | carousel_7
    tiktok: caption | video_script | shorts_script youtube: description | video_script | shorts_script pinterest:
    pin_description threads: single_post | thread_5 facebook: short_post substack_newsletter: essay_800w | essay_2000w
    substack_note: note reddit_thread: post_title_and_body newsletter: issue_600w email: subject_and_body podcast:
    episode_outline | show_notes lead_resource: lead_magnet_outline | one_pager case_study: case_study_writeup bluesky:
    single_post | thread_3 mastodon: single_post google_business: update_post"""


class CreateRepurposeJobRequestDict(TypedDict):
    source_type: RepurposeSourceTypeOrStr
    source_ref: NotRequired[str]
    source_text: NotRequired[str]
    source_title: NotRequired[str]
    medium: RepurposeMediumOrStr
    shape: str
