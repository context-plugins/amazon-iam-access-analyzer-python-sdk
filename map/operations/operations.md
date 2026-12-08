<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_iam_access_analyzer/apis/operations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_service_linked_analyzer

- **Route**: `PUT /service-linked-analyzer`
- **Auth**: `sigv4`
- **Signature**: `def create_service_linked_analyzer(*, body: ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateServiceLinkedAnalyzerResponse`
- **Returns (raw)**: `ApiResult[CreateServiceLinkedAnalyzerResponse, CreateServiceLinkedAnalyzerErrorBody]`
- **Error**: `CreateServiceLinkedAnalyzerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceLinkedAnalyzerRequest` | `amazon_iam_access_analyzer/models/service_linked_analyzer_request.py` |
| `ServiceLinkedAnalyzerRequestDict` | `amazon_iam_access_analyzer/models/service_linked_analyzer_request.py` |
| `CreateServiceLinkedAnalyzerResponse` | `amazon_iam_access_analyzer/models/create_service_linked_analyzer_response.py` |
| `CreateServiceLinkedAnalyzerErrorBody` | `amazon_iam_access_analyzer/errors/create_service_linked_analyzer_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.operations.delete_service_linked_analyzer

- **Route**: `DELETE /service-linked-analyzer/{analyzerName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_service_linked_analyzer(analyzer_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteServiceLinkedAnalyzerErrorBody]`
- **Error**: `DeleteServiceLinkedAnalyzerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteServiceLinkedAnalyzerErrorBody` | `amazon_iam_access_analyzer/errors/delete_service_linked_analyzer_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.operations.generate_finding_recommendation

- **Route**: `POST /recommendation/{id}`
- **Auth**: `sigv4`
- **Signature**: `def generate_finding_recommendation(id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `analyzer_arn`
- **Params**: `id_` — path `id` · `analyzer_arn` — query `analyzerArn`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, GenerateFindingRecommendationErrorBody]`
- **Error**: `GenerateFindingRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenerateFindingRecommendationErrorBody` | `amazon_iam_access_analyzer/errors/generate_finding_recommendation_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.operations.get_finding_recommendation

- **Route**: `GET /recommendation/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_finding_recommendation(id_: str, analyzer_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `analyzer_arn`
- **Params**: `id_` — path `id` · `analyzer_arn` — query `analyzerArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetFindingRecommendationResponse`
- **Returns (raw)**: `ApiResult[GetFindingRecommendationResponse, GetFindingRecommendationErrorBody]`
- **Error**: `GetFindingRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFindingRecommendationResponse` | `amazon_iam_access_analyzer/models/get_finding_recommendation_response.py` |
| `GetFindingRecommendationErrorBody` | `amazon_iam_access_analyzer/errors/get_finding_recommendation_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.operations.get_finding_v2

- **Route**: `GET /findingv2/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_finding_v2(id_: str, analyzer_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `analyzer_arn`
- **Params**: `id_` — path `id` · `analyzer_arn` — query `analyzerArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetFindingV2Response`
- **Returns (raw)**: `ApiResult[GetFindingV2Response, GetFindingV2ErrorBody]`
- **Error**: `GetFindingV2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFindingV2Response` | `amazon_iam_access_analyzer/models/get_finding_v2_response.py` |
| `GetFindingV2ErrorBody` | `amazon_iam_access_analyzer/errors/get_finding_v2_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.operations.list_findings_v2

- **Route**: `POST /findingv2`
- **Auth**: `sigv4`
- **Signature**: `def list_findings_v2(*, body: Findingv2Request | Findingv2RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFindingsV2Response`
- **Returns (raw)**: `ApiResult[ListFindingsV2Response, ListFindingsV2ErrorBody]`
- **Error**: `ListFindingsV2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Findingv2Request` | `amazon_iam_access_analyzer/models/findingv2_request.py` |
| `Findingv2RequestDict` | `amazon_iam_access_analyzer/models/findingv2_request.py` |
| `ListFindingsV2Response` | `amazon_iam_access_analyzer/models/list_findings_v2_response.py` |
| `ListFindingsV2ErrorBody` | `amazon_iam_access_analyzer/errors/list_findings_v2_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

