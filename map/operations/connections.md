<!-- Generated file — do not edit; regenerated with the SDK. -->

# Connections — operations

Accessor: `client.connections` · Source: `aidelly_ai/apis/connections.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connections.list_social_connections

- **Route**: `GET /social-connections`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_social_connections(*, x_aidelly_workspace_id: UUID | None = None, x_aidelly_brand_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `x_aidelly_brand_id` — header `x-aidelly-brand-id`
- **Returns (parsed)**: `SocialConnectionsEnvelope`
- **Returns (raw)**: `ApiResult[SocialConnectionsEnvelope, ListSocialConnectionsErrorBody]`
- **Error**: `ListSocialConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SocialConnectionsEnvelope` | `aidelly_ai/models/social_connections_envelope.py` |
| `ListSocialConnectionsErrorBody` | `aidelly_ai/errors/list_social_connections_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

