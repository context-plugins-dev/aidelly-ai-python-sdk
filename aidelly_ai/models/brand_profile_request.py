from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.brand_voice import BrandVoiceOrStr


class BrandProfileRequest(SdkBaseModel):
    business_name: Optional[str] = UNSET
    website: Optional[str] = UNSET
    industry: Optional[str] = UNSET
    position: Optional[str] = UNSET
    contact_email: Optional[EmailStr] = UNSET
    primary_color: Optional[str] = UNSET
    secondary_color: Optional[str] = UNSET
    brand_voice: Optional[BrandVoiceOrStr] = UNSET
    goals: Optional[list[str]] = UNSET
    writing_style: Optional[str] = UNSET
    target_audience: Optional[str] = UNSET


class BrandProfileRequestDict(TypedDict):
    business_name: NotRequired[str]
    website: NotRequired[str]
    industry: NotRequired[str]
    position: NotRequired[str]
    contact_email: NotRequired[EmailStr]
    primary_color: NotRequired[str]
    secondary_color: NotRequired[str]
    brand_voice: NotRequired[BrandVoiceOrStr]
    goals: NotRequired[list[str]]
    writing_style: NotRequired[str]
    target_audience: NotRequired[str]
