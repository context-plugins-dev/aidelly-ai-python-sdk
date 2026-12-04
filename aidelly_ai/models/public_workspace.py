from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.kind_aidelly_public_workspaces_api import KindAidellyPublicWorkspacesApiOrStr
from .enums.role_public_workspace import RolePublicWorkspaceOrStr


class PublicWorkspace(SdkBaseModel):
    id: Optional[UUID] = UNSET
    """Workspace ID to pass as ``x-aidelly-workspace-id`` or MCP ``workspace_id``."""

    slug: OptionalNullable[str] = UNSET
    name: Optional[str] = UNSET
    role: Optional[RolePublicWorkspaceOrStr] = UNSET
    """Caller's role in this workspace. ``owner`` is the billing owner; ``admin`` can manage members and approve posts;
    ``member`` can author posts but may require approval before they publish."""

    status: OptionalNullable[str] = UNSET
    kind: Optional[KindAidellyPublicWorkspacesApiOrStr] = UNSET
    is_owner: Optional[bool] = UNSET
    is_billing_owner: Optional[bool] = UNSET
    is_current: Optional[bool] = UNSET
    created_at: OptionalNullable[RFC3339DateTime] = UNSET


class PublicWorkspaceDict(TypedDict):
    id: NotRequired[UUID]
    slug: NotRequired[str | None]
    name: NotRequired[str]
    role: NotRequired[RolePublicWorkspaceOrStr]
    status: NotRequired[str | None]
    kind: NotRequired[KindAidellyPublicWorkspacesApiOrStr]
    is_owner: NotRequired[bool]
    is_billing_owner: NotRequired[bool]
    is_current: NotRequired[bool]
    created_at: NotRequired[RFC3339DateTime | None]
