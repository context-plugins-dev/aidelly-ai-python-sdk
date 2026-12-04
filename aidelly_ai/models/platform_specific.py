from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlatformSpecific(SdkBaseModel):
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

    board_id: Optional[str] = UNSET
    """Pinterest board id returned by aidelly_list_pinterest_boards."""

    board_id2: Optional[str] = Field(default=UNSET, alias="boardId")
    """Camel-case alias for Pinterest board_id."""


class PlatformSpecificDict(TypedDict):
    board_id: NotRequired[str]
    board_id2: NotRequired[str]
