from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_type_variant_qhcmno import DocumentTypeVariantQhcmnoOrStr


class BrainDocumentsRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    text: Optional[str] = UNSET
    """Document text. Supply exactly one of text or source_url."""

    source_url: Optional[str] = UNSET
    """Public http(s) URL of a PDF, DOCX, TXT or Markdown file (10 MB max). Web pages (HTML) are not accepted; send
    their text as text instead."""

    title: Optional[str] = UNSET
    description: Optional[str] = UNSET
    document_type: Optional[DocumentTypeVariantQhcmnoOrStr] = UNSET
    tags: Optional[list[str]] = UNSET


class BrainDocumentsRequestDict(TypedDict):
    text: NotRequired[str]
    source_url: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    document_type: NotRequired[DocumentTypeVariantQhcmnoOrStr]
    tags: NotRequired[list[str]]
