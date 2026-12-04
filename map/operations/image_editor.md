<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImageEditor — operations

Accessor: `client.image_editor` · Source: `aidelly_ai/apis/image_editor.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.image_editor.list_image_editor_outputs

- **Route**: `GET /image-editor/outputs`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_image_editor_outputs(*, limit: int | None = 50, cursor: str | None = None, x_aidelly_workspace_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id`
- **Returns (parsed)**: `GenericListResponse`
- **Returns (raw)**: `ApiResult[GenericListResponse, ListImageEditorOutputsErrorBody]`
- **Error**: `ListImageEditorOutputsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenericListResponse` | `aidelly_ai/models/generic_list_response.py` |
| `ListImageEditorOutputsErrorBody` | `aidelly_ai/errors/list_image_editor_outputs_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

