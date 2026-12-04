<!-- Generated file — do not edit; regenerated with the SDK. -->

# Analytics — operations

Accessor: `client.analytics` · Source: `aidelly_ai/apis/analytics.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.analytics.get_analytics_summary

- **Route**: `GET /analytics/summary`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_analytics_summary(*, timeframe: str | None = "7d", start_date: Date | None = None, end_date: Date | None = None, include_insights: bool | None = True, include_activity: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `timeframe` — query · `start_date` — query `startDate` · `end_date` — query `endDate` · `include_insights` — query `includeInsights` · `include_activity` — query `includeActivity`
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetAnalyticsSummaryErrorBody]`
- **Error**: `GetAnalyticsSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetAnalyticsSummaryErrorBody` | `aidelly_ai/errors/get_analytics_summary_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.analytics.get_analytics_unified

- **Route**: `GET /analytics/unified`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_analytics_unified(from_: Date, to: Date, *, platforms: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `from_`, `to`
- **Params**: `from_` — query `from` · `to` — query · `platforms` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, GetAnalyticsUnifiedErrorBody]`
- **Error**: `GetAnalyticsUnifiedErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `GetAnalyticsUnifiedErrorBody` | `aidelly_ai/errors/get_analytics_unified_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.analytics.list_analytics_insights

- **Route**: `GET /analytics/insights`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_analytics_insights(*, platforms: str | None = None, limit: int | None = 10, type_: str | None = None, dismissed: DismissedOrStr | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `platforms` — query · `limit` — query · `type_` — query `type` · `dismissed` — query · `cursor` — query
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, ListAnalyticsInsightsErrorBody]`
- **Error**: `ListAnalyticsInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DismissedOrStr` | `aidelly_ai/models/enums/dismissed.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `ListAnalyticsInsightsErrorBody` | `aidelly_ai/errors/list_analytics_insights_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.analytics.regenerate_analytics_insights

- **Route**: `POST /analytics/insights`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def regenerate_analytics_insights(idempotency_key: str, body: AnalyticsInsightsRequest | AnalyticsInsightsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, RegenerateAnalyticsInsightsErrorBody]`
- **Error**: `RegenerateAnalyticsInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 429, 500] · `RawError` [503, anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyticsInsightsRequest` | `aidelly_ai/models/analytics_insights_request.py` |
| `AnalyticsInsightsRequestDict` | `aidelly_ai/models/analytics_insights_request.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `RegenerateAnalyticsInsightsErrorBody` | `aidelly_ai/errors/regenerate_analytics_insights_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

### client.analytics.update_analytics_insight

- **Route**: `PATCH /analytics/insights`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_analytics_insight(idempotency_key: str, body: AnalyticsInsightsRequestUpdateAnalyticsInsight | AnalyticsInsightsRequestUpdateAnalyticsInsightDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `body`
- **Params**: `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `UsageEnvelope`
- **Returns (raw)**: `ApiResult[UsageEnvelope, UpdateAnalyticsInsightErrorBody]`
- **Error**: `UpdateAnalyticsInsightErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorEnvelope` [400, 401, 403, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyticsInsightsRequestUpdateAnalyticsInsight` | `aidelly_ai/models/analytics_insights_request_update_analytics_insight.py` |
| `AnalyticsInsightsRequestUpdateAnalyticsInsightDict` | `aidelly_ai/models/analytics_insights_request_update_analytics_insight.py` |
| `UsageEnvelope` | `aidelly_ai/models/usage_envelope.py` |
| `UpdateAnalyticsInsightErrorBody` | `aidelly_ai/errors/update_analytics_insight_error.py` |
| `ErrorEnvelope` | `aidelly_ai/models/error_envelope.py` |

