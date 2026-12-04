<!-- Generated file — do not edit; regenerated with the SDK. -->

# BrandInterview — operations

Accessor: `client.brand_interview` · Source: `aidelly_ai/apis/brand_interview.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.brand_interview.generate_brand_interview_questions

- **Route**: `POST /ideas/interview/questions`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def generate_brand_interview_questions(idempotency_key: str, *, x_aidelly_workspace_id: UUID | None = None, body: IdeasInterviewQuestionsRequest | IdeasInterviewQuestionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `x_aidelly_workspace_id` — header `x-aidelly-workspace-id` · `body` — JSON body
- **Returns (parsed)**: `IdeasInterviewQuestionsResponse`
- **Returns (raw)**: `ApiResult[IdeasInterviewQuestionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `IdeasInterviewQuestionsRequest` | `aidelly_ai/models/ideas_interview_questions_request.py` |
| `IdeasInterviewQuestionsRequestDict` | `aidelly_ai/models/ideas_interview_questions_request.py` |
| `IdeasInterviewQuestionsResponse` | `aidelly_ai/models/ideas_interview_questions_response.py` |

