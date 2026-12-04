<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClientReviewLinks — operations

Accessor: `client.client_review_links` · Source: `aidelly_ai/apis/client_review_links.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.client_review_links.create_client_review_link

- **Route**: `POST /client-review-links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_client_review_link(idempotency_key: str, body: ClientReviewLinksRequest | ClientReviewLinksRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `ClientReviewLinksResponseCreateClientReviewLink`
- **Returns (raw)**: `ApiResult[ClientReviewLinksResponseCreateClientReviewLink, CreateClientReviewLinkErrorBody]`
- **Error**: `CreateClientReviewLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientReviewLinksRequest` | `aidelly_ai/models/client_review_links_request.py` |
| `ClientReviewLinksRequestDict` | `aidelly_ai/models/client_review_links_request.py` |
| `ClientReviewLinksResponseCreateClientReviewLink` | `aidelly_ai/models/client_review_links_response_create_client_review_link.py` |
| `CreateClientReviewLinkErrorBody` | `aidelly_ai/errors/create_client_review_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.client_review_links.list_client_review_links

- **Route**: `GET /client-review-links`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_client_review_links(*, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ClientReviewLinksResponse`
- **Returns (raw)**: `ApiResult[ClientReviewLinksResponse, ListClientReviewLinksErrorBody]`
- **Error**: `ListClientReviewLinksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientReviewLinksResponse` | `aidelly_ai/models/client_review_links_response.py` |
| `ListClientReviewLinksErrorBody` | `aidelly_ai/errors/list_client_review_links_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.client_review_links.revoke_client_review_link

- **Route**: `DELETE /client-review-links/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def revoke_client_review_link(id_: UUID, idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ClientReviewLinksResponseRevokeClientReviewLink`
- **Returns (raw)**: `ApiResult[ClientReviewLinksResponseRevokeClientReviewLink, RevokeClientReviewLinkErrorBody]`
- **Error**: `RevokeClientReviewLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientReviewLinksResponseRevokeClientReviewLink` | `aidelly_ai/models/client_review_links_response_revoke_client_review_link.py` |
| `RevokeClientReviewLinkErrorBody` | `aidelly_ai/errors/revoke_client_review_link_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

