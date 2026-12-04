<!-- Generated file — do not edit; regenerated with the SDK. -->

# Activity — operations

Accessor: `client.activity` · Source: `aidelly_ai/apis/activity.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.activity.list_activity

- **Route**: `GET /activity`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_activity(*, action: str | None = None, actor_type: ActorTypeListActivityOrStr | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, limit: int | None = 50, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `action` — query · `actor_type` — query · `since` — query · `until` — query · `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `ActivityListEnvelope`
- **Returns (raw)**: `ApiResult[ActivityListEnvelope, ListActivityErrorBody]`
- **Error**: `ListActivityErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ActorTypeListActivityOrStr` | `aidelly_ai/models/enums/actor_type_list_activity.py` |
| `ActivityListEnvelope` | `aidelly_ai/models/activity_list_envelope.py` |
| `ListActivityErrorBody` | `aidelly_ai/errors/list_activity_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

