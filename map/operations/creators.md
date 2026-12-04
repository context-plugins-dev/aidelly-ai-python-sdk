<!-- Generated file — do not edit; regenerated with the SDK. -->

# Creators — operations

Accessor: `client.creators` · Source: `aidelly_ai/apis/creators.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.creators.add_creator

- **Route**: `POST /creators`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def add_creator(idempotency_key: str, body: CreatorsRequest | CreatorsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `GenericResponse`
- **Returns (raw)**: `ApiResult[GenericResponse, AddCreatorErrorBody]`
- **Error**: `AddCreatorErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreatorsRequest` | `aidelly_ai/models/creators_request.py` |
| `CreatorsRequestDict` | `aidelly_ai/models/creators_request.py` |
| `GenericResponse` | `aidelly_ai/models/generic_response.py` |
| `AddCreatorErrorBody` | `aidelly_ai/errors/add_creator_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.creators.list_creators

- **Route**: `GET /creators`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_creators(*, include_archived: bool | None = False, platform: PlatformAidellyPublicCreatorsApiOrStr | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_archived` — query · `platform` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericListResponse`
- **Returns (raw)**: `ApiResult[GenericListResponse, ListCreatorsErrorBody]`
- **Error**: `ListCreatorsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlatformAidellyPublicCreatorsApiOrStr` | `aidelly_ai/models/enums/platform_aidelly_public_creators_api.py` |
| `GenericListResponse` | `aidelly_ai/models/generic_list_response.py` |
| `ListCreatorsErrorBody` | `aidelly_ai/errors/list_creators_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

