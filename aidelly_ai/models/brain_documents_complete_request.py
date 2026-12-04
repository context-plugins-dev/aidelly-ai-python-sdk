from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_type_variant_qhcmno import DocumentTypeVariantQhcmnoOrStr


class BrainDocumentsCompleteRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    title: Optional[str] = UNSET
    description: Optional[str] = UNSET
    document_type: Optional[DocumentTypeVariantQhcmnoOrStr] = UNSET
    tags: Optional[list[str]] = UNSET


class BrainDocumentsCompleteRequestDict(TypedDict):
    title: NotRequired[str]
    description: NotRequired[str]
    document_type: NotRequired[DocumentTypeVariantQhcmnoOrStr]
    tags: NotRequired[list[str]]
