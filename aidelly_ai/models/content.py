from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.draft_kind_aidelly_public_posts_api import DraftKindAidellyPublicPostsApiOrStr
from .enums.facebook_destination_content import FacebookDestinationContentOrStr
from .enums.instagram_destination_content import InstagramDestinationContentOrStr
from .first_comment import FirstComment, FirstCommentDict
from .platform_specific import PlatformSpecific, PlatformSpecificDict
from .thread import Thread, ThreadDict
from .unions.medium_content_any_of import MediumContentAnyOf, MediumContentAnyOfDict


class Content(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    text: str
    media: Optional[list[MediumContentAnyOf]] = UNSET
    """Media attachments. Supplying multiple items automatically creates a carousel/slideshow on platforms that support
    it (Instagram, Facebook, TikTok). Use ``read_url`` returned by ``POST /media/upload-url`` for each ``media[].url``.
    Truncated or corrupt images are rejected at upload and publish preflight with a clear validation error. When
    ``type`` is omitted it is resolved from the media-library row (``application/pdf`` → ``document``), so an uploaded
    PDF is no longer stored as an image.
    - **Instagram**: 2–10 images → carousel; 1 video → reel (or ``platform_specific.contentType: "reel"``)
    - **TikTok**: all images → photo carousel; 1 video → video post or draft
    - **Facebook**: 2+ images → carousel; 1 video → video post
    - **LinkedIn**: one ``type: "document"`` PDF (≤100 MB, ≤300 pages) → swipeable document post. Documents are
        LinkedIn-only and cannot be mixed with images or videos; other platforms return ``422
        PUBLIC_API_DOCUMENT_UNSUPPORTED_PLATFORM``. The size and format checks run at create time; the page-count check
        runs at publish."""

    media_urls: Optional[list[str]] = UNSET
    """Agent-friendly alias for image URLs. Prefer ``content.media[].url`` for new calls."""

    image_url: Optional[str] = UNSET
    """Single image URL alias. Prefer ``content.media[].url`` for new calls."""

    link: Optional[str] = UNSET
    title: Optional[str] = UNSET
    hashtags: Optional[list[str]] = UNSET
    mentions: Optional[list[str]] = UNSET
    instagram_destination: Optional[InstagramDestinationContentOrStr] = UNSET
    """Instagram destination for posts. Use "stories" for Story-only or "post_stories" for feed + Story."""

    facebook_destination: Optional[FacebookDestinationContentOrStr] = UNSET
    """Facebook destination for posts. Use "stories" for a Page Story only or "post_stories" for feed + Story. Behind
    the FACEBOOK_STORIES_ENABLED feature flag."""

    platform_specific: Optional[PlatformSpecific] = UNSET
    """Platform-specific options. Supported fields per platform:

    **Instagram**
    - ``contentType`` (``string``): ``"post"`` | ``"reel"`` | ``"story"``. Defaults to ``"reel"`` for a single video,
        ``"carousel"`` for multiple images, ``"post"`` otherwise.
    - ``instagramDestination`` / ``instagram_destination`` (``string``): ``"post"`` | ``"stories"`` |
        ``"post_stories"``. Use ``stories`` for Story-only or ``post_stories`` for feed + Story.
    - ``reelOptions.shareToFeed`` (``boolean``): Share reel to feed. Default ``true``.
    - ``reelOptions.trialReel.enabled`` (``boolean``): Publish as a trial reel to non-followers first. When enabled,
        ``shareToFeed`` is forced to ``false``.
    - ``reelOptions.trialReel.graduationStrategy`` (``string``): Required for trial reels. ``"MANUAL"`` graduates in
        Instagram; ``"SS_PERFORMANCE"`` graduates automatically based on performance.

    **TikTok**
    - ``postMode`` (``string``): ``"direct"`` (publish immediately) | ``"draft"`` (save to inbox for review). Default
        ``"direct"``.
    - ``postAsDraft`` (``boolean``): Shorthand for ``postMode: "draft"``.
    - ``title`` (``string``): Optional title shown in the TikTok inbox when posting as draft.
    - Aliases accepted for agents and normalized to camelCase: ``post_mode``, ``post_as_draft``,
        ``publish_immediately``.
    - ``photos`` (``array``): For photo carousels — array of ``{ url, order, caption? }`` objects (max 35). When all
        media items are images, TikTok automatically creates a photo carousel.
    - ``allowComments`` (``boolean``), ``allowDuet`` (``boolean``), ``allowStitch`` (``boolean``): Interaction controls.

    **Facebook**
    - ``fbPostType`` (``string``): ``"photo"`` | ``"carousel"``. Post type. ``"carousel"`` enables multi-card experience
        with child attachments. Defaults to ``"photo"``.
    - ``fbCarouselLink`` (``string``): Destination link for all cards in a carousel. Required when
        ``fbPostType="carousel"``.
    - ``fbCarouselCards`` (``array``): Optional per-card copy for carousel posts. Array of objects with ``name`` and
        ``description`` strings (max 5 items), index-aligned with media attachments. Example: ``[{ name: "Card 1",
        description: "First card" }, { name: "Card 2", description: "Second card" }]``.
    - ``enableFirstComment`` (``boolean``): Post an auto-comment after publishing.
    - ``firstCommentText`` (``string``): Text for the auto-comment.
    - ``facebookDestination`` / ``facebook_destination`` (``string``): ``"post"`` | ``"stories"`` | ``"post_stories"``.
        Publishes a Page Story via ``/photo_stories`` or ``/video_stories``. Story media must be 9:16; videos 3-60s
        (MP4/MOV); photos JPEG/PNG/BMP/GIF/TIFF under 10MB. Behind the ``FACEBOOK_STORIES_ENABLED`` feature flag.

    **Facebook Carousel Behavior (backward compatible)** Set ``fbPostType="carousel"`` to opt in to carousel format.
    When ``fbPostType`` is absent or set to ``"photo"``, the default behavior is used (single photo or video post).
    Absent or ``"photo"`` = backward compatible behavior.

    **Pinterest**
    - ``board_id`` / ``boardId`` (``string``): Board id returned by ``GET /accounts/pinterest/boards``. When omitted,
        Aidelly resolves a board in this order: (1) value in the request payload, (2) board saved on the connected
        Pinterest account (``platform_specific``), (3) workspace posting default, (4) user-level posting default.
        Publishing fails preflight if no board can be resolved.

    **LinkedIn**
    - ``contentType`` (``string``): ``"post"`` | ``"image"`` | ``"video"`` — auto-detected from media if not specified.

    **Threads**
    - ``replyControl`` (``string``): ``"everyone"`` | ``"accounts_you_follow"`` | ``"mentioned_only"``. Maps to the
        Threads API ``reply_control`` field. Defaults to the connection's saved Threads posting default, then
        ``"everyone"``.
    - ``topicTag`` (``string``): A single topic tag (Threads accepts at most one per post). Maps to ``topic_tag``.
    - ``allowlistedCountryCodes`` (``string[]``): ISO-3166 alpha-2 country codes that are allowed to see the post. Maps
        to ``allowlisted_country_codes``. Empty array publishes globally.
    - ``linkAttachmentUrl`` (``string``): URL to attach as the canonical link preview. Maps to ``link_attachment``.

    **Google Business** (``google_business``)
    - ``locationName`` (``string``, required): Full GBP location resource name, e.g.
        ``accounts/{accountId}/locations/{locationId}``. Use the ``id`` from ``/accounts`` for a ``google_business``
        row. Falls back to the connection's saved default location when omitted.
    - ``topicType`` (``string``): ``"STANDARD"`` | ``"EVENT"`` | ``"OFFER"`` | ``"ALERT"``. Defaults to ``"STANDARD"``.
    - ``languageCode`` (``string``): BCP-47 language tag (e.g. ``"en-US"``). Defaults to ``"en-US"``.
    - ``callToActionType`` (``string``): ``"BOOK"`` | ``"ORDER"`` | ``"SHOP"`` | ``"LEARN_MORE"`` | ``"SIGN_UP"`` |
        ``"CALL"``. Adds a CTA button to STANDARD posts only.
    - ``callToActionUrl`` (``string``): Required for every CTA except ``CALL``, which uses the phone number on the
        Business Profile.
    - ``event`` (``object``, required when ``topicType`` is ``"EVENT"``): ``{ title, schedule }`` where ``schedule``
        accepts ISO ``start``/``end`` strings or Google date/time objects (``startDate``, ``startTime``, ``endDate``,
        ``endTime``).
    - ``offer`` (``object``, required when ``topicType`` is ``"OFFER"``): ``{ schedule, couponCode?, redeemOnlineUrl?,
        termsConditions? }``.
    - ``alertType`` (``string``, required when ``topicType`` is ``"ALERT"``): Currently ``"COVID_19"``."""

    platform_specific2: Optional[dict[str, Any]] = Field(default=UNSET, alias="platformSpecific")
    """Alias for ``platform_specific`` (agent compatibility)."""

    first_comment: Optional[FirstComment] = UNSET
    """Auto-posts a comment on the published post. Honored on platforms whose ``capabilities.firstComment`` is true
    (Facebook, Instagram, LinkedIn, YouTube, X, Bluesky, Threads)."""

    thread: Optional[Thread] = UNSET
    """Native thread composition. Honored on platforms whose ``capabilities.thread`` is true (X, Bluesky, Threads). Each
    part publishes as a reply chained off the previous one. ``parts[0]`` is the root post and shares text with
    ``content.text``."""

    draft_kind: Optional[DraftKindAidellyPublicPostsApiOrStr] = UNSET
    """Indicates whether the composer authored a single post or a thread. Optional — when omitted, threads are inferred
    from ``thread.parts.length > 1``."""


class ContentDict(TypedDict):
    text: str
    media: NotRequired[list[MediumContentAnyOfDict]]
    media_urls: NotRequired[list[str]]
    image_url: NotRequired[str]
    link: NotRequired[str]
    title: NotRequired[str]
    hashtags: NotRequired[list[str]]
    mentions: NotRequired[list[str]]
    instagram_destination: NotRequired[InstagramDestinationContentOrStr]
    facebook_destination: NotRequired[FacebookDestinationContentOrStr]
    platform_specific: NotRequired[PlatformSpecificDict]
    platform_specific2: NotRequired[dict[str, Any]]
    first_comment: NotRequired[FirstCommentDict]
    thread: NotRequired[ThreadDict]
    draft_kind: NotRequired[DraftKindAidellyPublicPostsApiOrStr]
