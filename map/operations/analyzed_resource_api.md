<!-- Generated file — do not edit; regenerated with the SDK. -->

# AnalyzedResourceApi — operations

Accessor: `client.analyzed_resource_api` · Source: `amazon_iam_access_analyzer/apis/analyzed_resource_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.analyzed_resource_api.get_analyzed_resource

- **Route**: `GET /analyzed-resource`
- **Auth**: `sigv4`
- **Signature**: `def get_analyzed_resource(analyzer_arn: str, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_arn`, `resource_arn`
- **Params**: `analyzer_arn` — query `analyzerArn` · `resource_arn` — query `resourceArn`
- **Returns (parsed)**: `GetAnalyzedResourceResponse`
- **Returns (raw)**: `ApiResult[GetAnalyzedResourceResponse, GetAnalyzedResourceErrorBody]`
- **Error**: `GetAnalyzedResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAnalyzedResourceResponse` | `amazon_iam_access_analyzer/models/get_analyzed_resource_response.py` |
| `GetAnalyzedResourceErrorBody` | `amazon_iam_access_analyzer/errors/get_analyzed_resource_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzed_resource_api.list_analyzed_resources

- **Route**: `POST /analyzed-resource`
- **Auth**: `sigv4`
- **Signature**: `def list_analyzed_resources(*, body: AnalyzedResourceRequest | AnalyzedResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAnalyzedResourcesResponse`
- **Returns (raw)**: `ApiResult[ListAnalyzedResourcesResponse, ListAnalyzedResourcesErrorBody]`
- **Error**: `ListAnalyzedResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyzedResourceRequest` | `amazon_iam_access_analyzer/models/analyzed_resource_request.py` |
| `AnalyzedResourceRequestDict` | `amazon_iam_access_analyzer/models/analyzed_resource_request.py` |
| `ListAnalyzedResourcesResponse` | `amazon_iam_access_analyzer/models/list_analyzed_resources_response.py` |
| `ListAnalyzedResourcesErrorBody` | `amazon_iam_access_analyzer/errors/list_analyzed_resources_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

