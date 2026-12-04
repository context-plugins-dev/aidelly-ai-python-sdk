<!-- Generated file — do not edit; regenerated with the SDK. -->

# Posts — operations

Accessor: `client.posts` · Source: `aidelly_ai/apis/posts.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.posts.bulk_create_posts

- **Route**: `POST /posts/bulk`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def bulk_create_posts(idempotency_key: str, body: PostsBulkRequest | PostsBulkRequestDict, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id` · `body` — JSON body
- **Returns (parsed)**: `BulkPostsEnvelope`
- **Returns (raw)**: `ApiResult[BulkPostsEnvelope, BulkCreatePostsErrorBody]`
- **Error**: `BulkCreatePostsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostsBulkRequest` | `aidelly_ai/models/posts_bulk_request.py` |
| `PostsBulkRequestDict` | `aidelly_ai/models/posts_bulk_request.py` |
| `BulkPostsEnvelope` | `aidelly_ai/models/bulk_posts_envelope.py` |
| `BulkCreatePostsErrorBody` | `aidelly_ai/errors/bulk_create_posts_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.cancel_post

- **Route**: `POST /posts/{id}/cancel`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def cancel_post(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `PostEnvelope`
- **Returns (raw)**: `ApiResult[PostEnvelope, CancelPostErrorBody]`
- **Error**: `CancelPostErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostEnvelope` | `aidelly_ai/models/post_envelope.py` |
| `CancelPostErrorBody` | `aidelly_ai/errors/cancel_post_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.create_post

- **Route**: `POST /posts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_post(idempotency_key: str, body: CreatePostRequest | CreatePostRequestDict, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id` · `body` — JSON body
- **Returns (parsed)**: `PostEnvelope`
- **Returns (raw)**: `ApiResult[PostEnvelope, CreatePostErrorBody]`
- **Error**: `CreatePostErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreatePostRequest` | `aidelly_ai/models/create_post_request.py` |
| `CreatePostRequestDict` | `aidelly_ai/models/create_post_request.py` |
| `PostEnvelope` | `aidelly_ai/models/post_envelope.py` |
| `CreatePostErrorBody` | `aidelly_ai/errors/create_post_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.create_post_comment

- **Route**: `POST /posts/{id}/comments`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_post_comment(id_: UUID, idempotency_key: str, body: PostsCommentsRequest | PostsCommentsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `CommentEnvelope`
- **Returns (raw)**: `ApiResult[CommentEnvelope, CreatePostCommentErrorBody]`
- **Error**: `CreatePostCommentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostsCommentsRequest` | `aidelly_ai/models/posts_comments_request.py` |
| `PostsCommentsRequestDict` | `aidelly_ai/models/posts_comments_request.py` |
| `CommentEnvelope` | `aidelly_ai/models/comment_envelope.py` |
| `CreatePostCommentErrorBody` | `aidelly_ai/errors/create_post_comment_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.delete_post_comment

- **Route**: `DELETE /posts/{id}/comments/{commentId}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_post_comment(id_: UUID, comment_id: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `comment_id`, `idempotency_key`
- **Params**: `id_` — path `id` · `comment_id` — path `commentId` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `PostsCommentsResponse`
- **Returns (raw)**: `ApiResult[PostsCommentsResponse, DeletePostCommentErrorBody]`
- **Error**: `DeletePostCommentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostsCommentsResponse` | `aidelly_ai/models/posts_comments_response.py` |
| `DeletePostCommentErrorBody` | `aidelly_ai/errors/delete_post_comment_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.get_post

- **Route**: `GET /posts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_post(id_: UUID, *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `PostEnvelope`
- **Returns (raw)**: `ApiResult[PostEnvelope, GetPostErrorBody]`
- **Error**: `GetPostErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostEnvelope` | `aidelly_ai/models/post_envelope.py` |
| `GetPostErrorBody` | `aidelly_ai/errors/get_post_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.get_post_analytics

- **Route**: `GET /posts/{id}/analytics`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_post_analytics(id_: UUID, *, granularity: GranularityOrStr | None = None, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `granularity` — query · `from_` — query `from` · `to` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `PostsAnalyticsResponse`
- **Returns (raw)**: `ApiResult[PostsAnalyticsResponse, GetPostAnalyticsErrorBody]`
- **Error**: `GetPostAnalyticsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GranularityOrStr` | `aidelly_ai/models/enums/granularity.py` |
| `PostsAnalyticsResponse` | `aidelly_ai/models/posts_analytics_response.py` |
| `GetPostAnalyticsErrorBody` | `aidelly_ai/errors/get_post_analytics_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.list_post_comments

- **Route**: `GET /posts/{id}/comments`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_post_comments(id_: UUID, *, limit: int | None = 50, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `CommentListEnvelope`
- **Returns (raw)**: `ApiResult[CommentListEnvelope, ListPostCommentsErrorBody]`
- **Error**: `ListPostCommentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CommentListEnvelope` | `aidelly_ai/models/comment_list_envelope.py` |
| `ListPostCommentsErrorBody` | `aidelly_ai/errors/list_post_comments_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.list_posts

- **Route**: `GET /posts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_posts(*, platform: PlatformOrStr | None = None, status: PostStatusOrStr | None = None, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, limit: int | None = 25, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `platform` — query · `status` — query · `from_` — query `from` · `to` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `PostListEnvelope`
- **Returns (raw)**: `ApiResult[PostListEnvelope, ListPostsErrorBody]`
- **Error**: `ListPostsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlatformOrStr` | `aidelly_ai/models/enums/platform.py` |
| `PostStatusOrStr` | `aidelly_ai/models/enums/post_status.py` |
| `PostListEnvelope` | `aidelly_ai/models/post_list_envelope.py` |
| `ListPostsErrorBody` | `aidelly_ai/errors/list_posts_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.update_post

- **Route**: `PATCH /posts/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_post(id_: UUID, idempotency_key: str, body: dict[str, Any], *, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id` · `body` — JSON body
- **Returns (parsed)**: `PostEnvelope`
- **Returns (raw)**: `ApiResult[PostEnvelope, UpdatePostErrorBody]`
- **Error**: `UpdatePostErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 404, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostEnvelope` | `aidelly_ai/models/post_envelope.py` |
| `UpdatePostErrorBody` | `aidelly_ai/errors/update_post_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

### client.posts.update_post_comment

- **Route**: `PATCH /posts/{id}/comments/{commentId}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_post_comment(id_: UUID, comment_id: UUID, idempotency_key: str, body: PostsCommentsRequestUpdatePostComment | PostsCommentsRequestUpdatePostCommentDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `comment_id`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `comment_id` — path `commentId` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `CommentEnvelope`
- **Returns (raw)**: `ApiResult[CommentEnvelope, UpdatePostCommentErrorBody]`
- **Error**: `UpdatePostCommentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelopeAidellyPublicPostsApi` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostsCommentsRequestUpdatePostComment` | `aidelly_ai/models/posts_comments_request_update_post_comment.py` |
| `PostsCommentsRequestUpdatePostCommentDict` | `aidelly_ai/models/posts_comments_request_update_post_comment.py` |
| `CommentEnvelope` | `aidelly_ai/models/comment_envelope.py` |
| `UpdatePostCommentErrorBody` | `aidelly_ai/errors/update_post_comment_error.py` |
| `ErrorEnvelopeAidellyPublicPostsApi` | `aidelly_ai/models/error_envelope_aidelly_public_posts_api.py` |

