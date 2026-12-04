from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypeAlias

from .core import AsyncAuthScheme, AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AuthSchemes:
    bearer_auth: AuthScheme
    oauth2: AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AsyncAuthSchemes:
    bearer_auth: AsyncAuthScheme
    oauth2: AsyncAuthScheme


Oauth2Scope: TypeAlias = Literal[
    "posts:write",
    "posts:read",
    "photos:write",
    "media:write",
    "connections:read",
    "webhooks:manage",
    "approvals:read",
    "approvals:write",
    "inbox:read",
    "inbox:write",
    "automations:read",
    "automations:write",
    "queues:read",
    "queues:write",
    "destination-presets:read",
    "destination-presets:write",
    "calendar:read",
    "calendar:write",
    "analytics:read",
    "analytics:write",
    "brand:read",
    "brand:write",
    "workspaces:read",
    "workspaces:write",
    "team:read",
    "team:write",
    "repurpose:read",
    "repurpose:write",
    "ideas:read",
    "ideas:write",
    "links:read",
    "links:write",
    "connect_links:read",
    "connect_links:write",
    "bio:read",
    "bio:write",
    "image_editor:read",
    "image_editor:write",
    "viral_trends:read",
    "creators:read",
    "creators:write",
    "competitors:read",
    "competitors:write",
    "reports:read",
    "reports:write",
    "tasks:read",
    "tasks:write",
    "white-label:read",
    "white-label:write",
    "drafts:read",
    "drafts:write",
    "activity:read",
    "credits:read",
    "comments:read",
    "comments:write",
    "prompts:read",
    "prompts:write",
]
"""``posts:write``: Create and modify posts. ``posts:read``: Read access to posts. ``photos:write``: Create and modify
photos. ``media:write``: Create and modify media. ``connections:read``: Read access to connections. ``webhooks:manage``:
Manage webhooks. ``approvals:read``: Read access to approvals. ``approvals:write``: Create and modify approvals.
``inbox:read``: Read access to inbox. ``inbox:write``: Create and modify inbox. ``automations:read``: Read access to
automations. ``automations:write``: Create and modify automations. ``queues:read``: Read access to queues.
``queues:write``: Create and modify queues. ``destination-presets:read``: Read access to destination-presets.
``destination-presets:write``: Create and modify destination-presets. ``calendar:read``: Read access to calendar.
``calendar:write``: Create and modify calendar. ``analytics:read``: Read access to analytics. ``analytics:write``:
Create and modify analytics. ``brand:read``: Read access to brand. ``brand:write``: Create and modify brand.
``workspaces:read``: Read access to workspaces. ``workspaces:write``: Create and modify workspaces. ``team:read``: Read
access to team. ``team:write``: Create and modify team. ``repurpose:read``: Read access to repurpose.
``repurpose:write``: Create and modify repurpose. ``ideas:read``: Read access to ideas. ``ideas:write``: Create and
modify ideas. ``links:read``: Read access to links. ``links:write``: Create and modify links. ``connect_links:read``:
Read access to connect_links. ``connect_links:write``: Create and modify connect_links. ``bio:read``: Read access to
bio. ``bio:write``: Create and modify bio. ``image_editor:read``: Read access to image_editor. ``image_editor:write``:
Create and modify image_editor. ``viral_trends:read``: Read access to viral_trends. ``creators:read``: Read access to
creators. ``creators:write``: Create and modify creators. ``competitors:read``: Read access to competitors.
``competitors:write``: Create and modify competitors. ``reports:read``: Read access to reports. ``reports:write``:
Create and modify reports. ``tasks:read``: Read access to tasks. ``tasks:write``: Create and modify tasks.
``white-label:read``: Read access to white-label. ``white-label:write``: Create and modify white-label. ``drafts:read``:
Read access to drafts. ``drafts:write``: Create and modify drafts. ``activity:read``: Read access to activity.
``credits:read``: Read access to credits. ``comments:read``: Read access to comments. ``comments:write``: Create and
modify comments. ``prompts:read``: Read access to prompts. ``prompts:write``: Create and modify prompts."""
