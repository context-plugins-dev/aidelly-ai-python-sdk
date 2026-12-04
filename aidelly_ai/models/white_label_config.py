from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.button_text_color import ButtonTextColorOrStr
from .enums.logo_text_font_format import LogoTextFontFormatOrStr
from .enums.sidebar_logo_mode import SidebarLogoModeOrStr
from .white_label_domain_white_label_config import (
    WhiteLabelDomainWhiteLabelConfig,
    WhiteLabelDomainWhiteLabelConfigDict,
)


class WhiteLabelConfig(SdkBaseModel):
    brand_name: str
    """Agency brand name displayed to white-label clients."""

    primary_color: str
    """Hex color for primary brand elements."""

    button_text_color: ButtonTextColorOrStr
    """Text/icon color override for brand-colored buttons."""

    logo_url: OptionalNullable[str] = UNSET
    """Light-mode square logo URL."""

    dark_logo_url: OptionalNullable[str] = UNSET
    """Dark-mode square logo URL."""

    sidebar_logo_mode: SidebarLogoModeOrStr
    """Sidebar rendering mode for logo."""

    sidebar_full_logo_url: OptionalNullable[str] = UNSET
    """Light-mode full sidebar logo URL."""

    sidebar_dark_full_logo_url: OptionalNullable[str] = UNSET
    """Dark-mode full sidebar logo URL."""

    logo_text_font_url: OptionalNullable[str] = UNSET
    """Custom font URL for logo text (mark_text mode)."""

    logo_text_font_family: OptionalNullable[str] = UNSET
    """Font family name for logo text."""

    logo_text_font_format: OptionalNullable[LogoTextFontFormatOrStr] = UNSET
    """Font file format."""

    logo_text_font_storage_path: OptionalNullable[str] = UNSET
    """Internal storage path for uploaded font."""

    logo_text_font_license_attested_at: OptionalNullable[str] = UNSET
    """ISO timestamp when font license was attested."""

    favicon_url: OptionalNullable[str] = UNSET
    """Favicon URL for branded pages."""

    og_image_url: OptionalNullable[str] = UNSET
    """Open Graph image for social shares."""

    support_url: OptionalNullable[str] = UNSET
    """Agency support/help page URL."""

    help_menu_url: OptionalNullable[str] = UNSET
    """In-app help menu link URL."""

    privacy_policy_url: OptionalNullable[str] = UNSET
    """Privacy policy URL."""

    terms_of_service_url: OptionalNullable[str] = UNSET
    """Terms of service URL."""

    support_email: OptionalNullable[EmailStr] = UNSET
    """Agency inbox email for support submissions."""

    email_from_name: OptionalNullable[str] = UNSET
    """From name for branded emails."""

    email_from_address: OptionalNullable[str] = UNSET
    """From email address for branded emails."""

    agency_staff_uses_custom_domain: bool
    """Whether agency staff access Aidelly at a custom domain."""

    show_oauth_interstitial: bool
    """Whether to show OAuth interstitial before redirects."""

    hide_earn: bool
    """Hide earnings/monetization from white-label clients."""

    hide_rewards: bool
    """Hide rewards and gamification surfaces."""

    hide_feature_requests: bool
    """Hide feature request UI."""

    hide_tier_badge: bool
    """Hide tier/plan badges."""

    hide_leaderboards: bool
    """Hide leaderboard surfaces."""

    suppress_member_welcome_email: OptionalNullable[bool] = UNSET
    """Tri-state override for member welcome emails."""

    watermark_url: OptionalNullable[str] = UNSET
    """Watermark image URL for reports."""

    watermark_settings: OptionalNullable[dict[str, Any]] = UNSET
    """Watermark configuration object."""

    watermark_enabled_by_default: bool
    """Whether watermark appears on newly generated reports."""

    domain: Optional[WhiteLabelDomainWhiteLabelConfig] = UNSET
    """Current custom domain status and DNS instructions (read-only)."""


class WhiteLabelConfigDict(TypedDict):
    brand_name: str
    primary_color: str
    button_text_color: ButtonTextColorOrStr
    logo_url: NotRequired[str | None]
    dark_logo_url: NotRequired[str | None]
    sidebar_logo_mode: SidebarLogoModeOrStr
    sidebar_full_logo_url: NotRequired[str | None]
    sidebar_dark_full_logo_url: NotRequired[str | None]
    logo_text_font_url: NotRequired[str | None]
    logo_text_font_family: NotRequired[str | None]
    logo_text_font_format: NotRequired[LogoTextFontFormatOrStr | None]
    logo_text_font_storage_path: NotRequired[str | None]
    logo_text_font_license_attested_at: NotRequired[str | None]
    favicon_url: NotRequired[str | None]
    og_image_url: NotRequired[str | None]
    support_url: NotRequired[str | None]
    help_menu_url: NotRequired[str | None]
    privacy_policy_url: NotRequired[str | None]
    terms_of_service_url: NotRequired[str | None]
    support_email: NotRequired[EmailStr | None]
    email_from_name: NotRequired[str | None]
    email_from_address: NotRequired[str | None]
    agency_staff_uses_custom_domain: bool
    show_oauth_interstitial: bool
    hide_earn: bool
    hide_rewards: bool
    hide_feature_requests: bool
    hide_tier_badge: bool
    hide_leaderboards: bool
    suppress_member_welcome_email: NotRequired[bool | None]
    watermark_url: NotRequired[str | None]
    watermark_settings: NotRequired[dict[str, Any] | None]
    watermark_enabled_by_default: bool
    domain: NotRequired[WhiteLabelDomainWhiteLabelConfigDict]
