<!-- Generated file — do not edit; regenerated with the SDK. -->

# DestinationPresets — operations

Accessor: `client.destination_presets` · Source: `aidelly_ai/apis/destination_presets.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.destination_presets.create_destination_preset

- **Route**: `POST /destination-presets`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_destination_preset(idempotency_key: str, body: DestinationPresetsRequest | DestinationPresetsRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `DestinationPresetsResponseCreateDestinationPreset`
- **Returns (raw)**: `ApiResult[DestinationPresetsResponseCreateDestinationPreset, CreateDestinationPresetErrorBody]`
- **Error**: `CreateDestinationPresetErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 409, 422, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationPresetsRequest` | `aidelly_ai/models/destination_presets_request.py` |
| `DestinationPresetsRequestDict` | `aidelly_ai/models/destination_presets_request.py` |
| `DestinationPresetsResponseCreateDestinationPreset` | `aidelly_ai/models/destination_presets_response_create_destination_preset.py` |
| `CreateDestinationPresetErrorBody` | `aidelly_ai/errors/create_destination_preset_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.destination_presets.list_destination_presets

- **Route**: `GET /destination-presets`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def list_destination_presets(*, limit: int | None = 20, offset: int | None = 0, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `DestinationPresetsResponse`
- **Returns (raw)**: `ApiResult[DestinationPresetsResponse, ListDestinationPresetsErrorBody]`
- **Error**: `ListDestinationPresetsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationPresetsResponse` | `aidelly_ai/models/destination_presets_response.py` |
| `ListDestinationPresetsErrorBody` | `aidelly_ai/errors/list_destination_presets_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.destination_presets.preview_destination_preset

- **Route**: `POST /destination-presets/{id}/preview`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def preview_destination_preset(id_: UUID, idempotency_key: str, body: DestinationPresetsPreviewRequest | DestinationPresetsPreviewRequestDict, *, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `idempotency_key`, `body`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `DestinationPresetsPreviewResponse`
- **Returns (raw)**: `ApiResult[DestinationPresetsPreviewResponse, PreviewDestinationPresetErrorBody]`
- **Error**: `PreviewDestinationPresetErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationPresetsPreviewRequest` | `aidelly_ai/models/destination_presets_preview_request.py` |
| `DestinationPresetsPreviewRequestDict` | `aidelly_ai/models/destination_presets_preview_request.py` |
| `DestinationPresetsPreviewResponse` | `aidelly_ai/models/destination_presets_preview_response.py` |
| `PreviewDestinationPresetErrorBody` | `aidelly_ai/errors/preview_destination_preset_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

