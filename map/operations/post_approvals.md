<!-- Generated file — do not edit; regenerated with the SDK. -->

# PostApprovals — operations

Accessor: `client.post_approvals` · Source: `aidelly_ai/apis/post_approvals.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.post_approvals.action_post_approval

- **Route**: `POST /posts/approvals`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def action_post_approval(idempotency_key: str, body: PostApprovalActionRequest | PostApprovalActionRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `PostsApprovalsResponseActionPostApproval`
- **Returns (raw)**: `ApiResult[PostsApprovalsResponseActionPostApproval, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PostApprovalActionRequest` | `aidelly_ai/models/post_approval_action_request.py` |
| `PostApprovalActionRequestDict` | `aidelly_ai/models/post_approval_action_request.py` |
| `PostsApprovalsResponseActionPostApproval` | `aidelly_ai/models/posts_approvals_response_action_post_approval.py` |

### client.post_approvals.list_pending_approvals

- **Route**: `GET /posts/approvals`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_pending_approvals(*, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `PostsApprovalsResponse`
- **Returns (raw)**: `ApiResult[PostsApprovalsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PostsApprovalsResponse` | `aidelly_ai/models/posts_approvals_response.py` |

### client.post_approvals.list_post_approval_events

- **Route**: `GET /posts/approvals/{id}/events`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_post_approval_events(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `PostsApprovalsEventsResponse`
- **Returns (raw)**: `ApiResult[PostsApprovalsEventsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PostsApprovalsEventsResponse` | `aidelly_ai/models/posts_approvals_events_response.py` |

