from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.kind_aidelly_public_workspaces_api import KindAidellyPublicWorkspacesApiOrStr
from .enums.role import RoleOrStr
from .enums.workspace_type import WorkspaceTypeOrStr


class Workspace(SdkBaseModel):
    """A workspace object representing an Aidelly workspace"""

    id: Optional[UUID] = UNSET
    slug: OptionalNullable[str] = UNSET
    name: Optional[str] = UNSET
    role: Optional[RoleOrStr] = UNSET
    status: OptionalNullable[str] = UNSET
    kind: Optional[KindAidellyPublicWorkspacesApiOrStr] = UNSET
    workspace_type: Optional[WorkspaceTypeOrStr] = UNSET
    is_owner: Optional[bool] = UNSET
    is_billing_owner: Optional[bool] = UNSET
    is_current: Optional[bool] = UNSET
    created_at: OptionalNullable[RFC3339DateTime] = UNSET
    updated_at: OptionalNullable[RFC3339DateTime] = UNSET


class WorkspaceDict(TypedDict):
    id: NotRequired[UUID]
    slug: NotRequired[str | None]
    name: NotRequired[str]
    role: NotRequired[RoleOrStr]
    status: NotRequired[str | None]
    kind: NotRequired[KindAidellyPublicWorkspacesApiOrStr]
    workspace_type: NotRequired[WorkspaceTypeOrStr]
    is_owner: NotRequired[bool]
    is_billing_owner: NotRequired[bool]
    is_current: NotRequired[bool]
    created_at: NotRequired[RFC3339DateTime | None]
    updated_at: NotRequired[RFC3339DateTime | None]
