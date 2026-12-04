<!-- Generated file — do not edit; regenerated with the SDK. -->

# ScheduledPosts — operations

Accessor: `client.scheduled_posts` · Source: `aidelly_ai/apis/scheduled_posts.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scheduled_posts.cancel_scheduled_post

- **Route**: `DELETE /scheduled-posts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def cancel_scheduled_post(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ScheduledPostsResponseCancelScheduledPost`
- **Returns (raw)**: `ApiResult[ScheduledPostsResponseCancelScheduledPost, CancelScheduledPostErrorBody]`
- **Error**: `CancelScheduledPostErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScheduledPostsResponseCancelScheduledPost` | `aidelly_ai/models/scheduled_posts_response_cancel_scheduled_post.py` |
| `CancelScheduledPostErrorBody` | `aidelly_ai/errors/cancel_scheduled_post_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.scheduled_posts.create_scheduled_post

- **Route**: `POST /scheduled-posts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_scheduled_post(idempotency_key: str, body: CreateScheduledPostRequest | CreateScheduledPostRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `ScheduledPostsResponse`
- **Returns (raw)**: `ApiResult[ScheduledPostsResponse, CreateScheduledPostErrorBody]`
- **Error**: `CreateScheduledPostErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateScheduledPostRequest` | `aidelly_ai/models/create_scheduled_post_request.py` |
| `CreateScheduledPostRequestDict` | `aidelly_ai/models/create_scheduled_post_request.py` |
| `ScheduledPostsResponse` | `aidelly_ai/models/scheduled_posts_response.py` |
| `CreateScheduledPostErrorBody` | `aidelly_ai/errors/create_scheduled_post_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.scheduled_posts.get_scheduled_post

- **Route**: `GET /scheduled-posts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_scheduled_post(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ScheduledPostsResponse`
- **Returns (raw)**: `ApiResult[ScheduledPostsResponse, GetScheduledPostErrorBody]`
- **Error**: `GetScheduledPostErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScheduledPostsResponse` | `aidelly_ai/models/scheduled_posts_response.py` |
| `GetScheduledPostErrorBody` | `aidelly_ai/errors/get_scheduled_post_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.scheduled_posts.list_scheduled_posts

- **Route**: `GET /scheduled-posts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_scheduled_posts(*, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, status: PostStatusOrStr | None = None, platform: PlatformOrStr | None = None, limit: int | None = 25, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `status` — query · `platform` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `PostListEnvelope`
- **Returns (raw)**: `ApiResult[PostListEnvelope, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PostStatusOrStr` | `aidelly_ai/models/enums/post_status.py` |
| `PlatformOrStr` | `aidelly_ai/models/enums/platform.py` |
| `PostListEnvelope` | `aidelly_ai/models/post_list_envelope.py` |

### client.scheduled_posts.update_scheduled_post

- **Route**: `PATCH /scheduled-posts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_scheduled_post(id_: UUID, idempotency_key: str, body: UpdateScheduledPostRequest | UpdateScheduledPostRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `ScheduledPostsResponseUpdateScheduledPost`
- **Returns (raw)**: `ApiResult[ScheduledPostsResponseUpdateScheduledPost, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `UpdateScheduledPostRequest` | `aidelly_ai/models/update_scheduled_post_request.py` |
| `UpdateScheduledPostRequestDict` | `aidelly_ai/models/update_scheduled_post_request.py` |
| `ScheduledPostsResponseUpdateScheduledPost` | `aidelly_ai/models/scheduled_posts_response_update_scheduled_post.py` |

