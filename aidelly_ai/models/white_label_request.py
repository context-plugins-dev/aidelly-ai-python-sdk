from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.button_text_color_white_label_request import ButtonTextColorWhiteLabelRequestOrStr
from .enums.logo_text_font_format_white_label_request import LogoTextFontFormatWhiteLabelRequestOrStr
from .enums.sidebar_logo_mode_white_label_request import SidebarLogoModeWhiteLabelRequestOrStr


class WhiteLabelRequest(SdkBaseModel):
    brand_name: Optional[str] = UNSET
    """Agency brand name shown to white-label clients."""

    primary_color: Optional[str] = UNSET
    """Hex color for primary brand color (e.g.,"""

    button_text_color: Optional[ButtonTextColorWhiteLabelRequestOrStr] = UNSET
    """Text/icon color on brand-colored buttons. 'auto' derives from luminance."""

    logo_url: OptionalNullable[str] = UNSET
    """Light-mode square logo URL."""

    dark_logo_url: OptionalNullable[str] = UNSET
    """Dark-mode square logo URL. Falls back to logo_url if not set."""

    sidebar_logo_mode: Optional[SidebarLogoModeWhiteLabelRequestOrStr] = UNSET
    """Sidebar rendering mode — square mark+text or full logo image."""

    sidebar_full_logo_url: OptionalNullable[str] = UNSET
    """Light-mode full sidebar logo URL (both mark and text)."""

    sidebar_dark_full_logo_url: OptionalNullable[str] = UNSET
    """Dark-mode full sidebar logo URL. Falls back to sidebar_full_logo_url if not set."""

    logo_text_font_url: OptionalNullable[str] = UNSET
    """Custom font URL for logo text in mark_text mode (must use https)."""

    logo_text_font_family: OptionalNullable[str] = UNSET
    """Font family name for logo text rendering."""

    logo_text_font_format: OptionalNullable[LogoTextFontFormatWhiteLabelRequestOrStr] = UNSET
    """Font file format (woff2, woff, ttf, or otf)."""

    logo_text_font_storage_path: OptionalNullable[str] = UNSET
    """Internal storage path for the uploaded font file."""

    logo_text_font_license_attested_at: OptionalNullable[str] = UNSET
    """ISO timestamp when font license was attested."""

    favicon_url: OptionalNullable[str] = UNSET
    """Favicon URL for branded pages."""

    og_image_url: OptionalNullable[str] = UNSET
    """Open Graph image for social shares."""

    support_url: OptionalNullable[str] = UNSET
    """URL to agency support/help page."""

    help_menu_url: OptionalNullable[str] = UNSET
    """URL for in-app help menu links."""

    privacy_policy_url: OptionalNullable[str] = UNSET
    """Privacy policy URL for branded emails and legal links."""

    terms_of_service_url: OptionalNullable[str] = UNSET
    """Terms of service URL for branded emails and legal links."""

    support_email: OptionalNullable[EmailStr] = UNSET
    """Agency inbox email for white-label support submissions."""

    email_from_name: OptionalNullable[str] = UNSET
    """From name for branded emails."""

    email_from_address: OptionalNullable[str] = UNSET
    """From email address for branded emails (must use a verified sending domain)."""

    agency_staff_uses_custom_domain: Optional[bool] = UNSET
    """Whether agency staff access Aidelly at a custom domain."""

    show_oauth_interstitial: Optional[bool] = UNSET
    """Whether to show OAuth interstitial before social platform redirects."""

    hide_earn: Optional[bool] = UNSET
    """Hide earnings/monetization surfaces from white-label clients."""

    hide_rewards: Optional[bool] = UNSET
    """Hide rewards and gamification surfaces."""

    hide_feature_requests: Optional[bool] = UNSET
    """Hide feature request UI."""

    hide_tier_badge: Optional[bool] = UNSET
    """Hide tier/plan badges."""

    suppress_member_welcome_email: OptionalNullable[bool] = UNSET
    """Tri-state override for member welcome emails. null = use plan default, true/false = explicit override."""

    watermark_url: OptionalNullable[str] = UNSET
    """Watermark image URL for reports."""

    watermark_settings: OptionalNullable[dict[str, Any]] = UNSET
    """Watermark configuration object (null resets to defaults)."""

    watermark_enabled_by_default: Optional[bool] = UNSET
    """Whether to include watermark on newly generated reports."""

    saved_brand_preset: OptionalNullable[dict[str, Any]] = UNSET
    """Optional saved branding preset snapshot. Set to null to clear the preset; omit to leave alone."""


class WhiteLabelRequestDict(TypedDict):
    brand_name: NotRequired[str]
    primary_color: NotRequired[str]
    button_text_color: NotRequired[ButtonTextColorWhiteLabelRequestOrStr]
    logo_url: NotRequired[str | None]
    dark_logo_url: NotRequired[str | None]
    sidebar_logo_mode: NotRequired[SidebarLogoModeWhiteLabelRequestOrStr]
    sidebar_full_logo_url: NotRequired[str | None]
    sidebar_dark_full_logo_url: NotRequired[str | None]
    logo_text_font_url: NotRequired[str | None]
    logo_text_font_family: NotRequired[str | None]
    logo_text_font_format: NotRequired[LogoTextFontFormatWhiteLabelRequestOrStr | None]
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
    agency_staff_uses_custom_domain: NotRequired[bool]
    show_oauth_interstitial: NotRequired[bool]
    hide_earn: NotRequired[bool]
    hide_rewards: NotRequired[bool]
    hide_feature_requests: NotRequired[bool]
    hide_tier_badge: NotRequired[bool]
    suppress_member_welcome_email: NotRequired[bool | None]
    watermark_url: NotRequired[str | None]
    watermark_settings: NotRequired[dict[str, Any] | None]
    watermark_enabled_by_default: NotRequired[bool]
    saved_brand_preset: NotRequired[dict[str, Any] | None]
