<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessPreviewApi — operations

Accessor: `client.access_preview_api` · Source: `amazon_iam_access_analyzer/apis/access_preview_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_preview_api.create_access_preview

- **Route**: `PUT /access-preview`
- **Auth**: `sigv4`
- **Signature**: `def create_access_preview(*, body: AccessPreviewRequest | AccessPreviewRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAccessPreviewResponse`
- **Returns (raw)**: `ApiResult[CreateAccessPreviewResponse, CreateAccessPreviewErrorBody]`
- **Error**: `CreateAccessPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccessPreviewRequest` | `amazon_iam_access_analyzer/models/access_preview_request.py` |
| `AccessPreviewRequestDict` | `amazon_iam_access_analyzer/models/access_preview_request.py` |
| `CreateAccessPreviewResponse` | `amazon_iam_access_analyzer/models/create_access_preview_response.py` |
| `CreateAccessPreviewErrorBody` | `amazon_iam_access_analyzer/errors/create_access_preview_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.access_preview_api.get_access_preview

- **Route**: `GET /access-preview/{accessPreviewId}`
- **Auth**: `sigv4`
- **Signature**: `def get_access_preview(access_preview_id: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `access_preview_id`, `analyzer_arn`
- **Params**: `access_preview_id` — path `accessPreviewId` · `analyzer_arn` — query `analyzerArn`
- **Returns (parsed)**: `GetAccessPreviewResponse`
- **Returns (raw)**: `ApiResult[GetAccessPreviewResponse, GetAccessPreviewErrorBody]`
- **Error**: `GetAccessPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAccessPreviewResponse` | `amazon_iam_access_analyzer/models/get_access_preview_response.py` |
| `GetAccessPreviewErrorBody` | `amazon_iam_access_analyzer/errors/get_access_preview_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.access_preview_api.list_access_preview_findings

- **Route**: `POST /access-preview/{accessPreviewId}`
- **Auth**: `sigv4`
- **Signature**: `def list_access_preview_findings(access_preview_id: str, *, body: AccessPreviewRequestListAccessPreviewFindings | AccessPreviewRequestListAccessPreviewFindingsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `access_preview_id`
- **Params**: `access_preview_id` — path `accessPreviewId` · `body` — JSON body
- **Returns (parsed)**: `ListAccessPreviewFindingsResponse`
- **Returns (raw)**: `ApiResult[ListAccessPreviewFindingsResponse, ListAccessPreviewFindingsErrorBody]`
- **Error**: `ListAccessPreviewFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccessPreviewRequestListAccessPreviewFindings` | `amazon_iam_access_analyzer/models/access_preview_request_list_access_preview_findings.py` |
| `AccessPreviewRequestListAccessPreviewFindingsDict` | `amazon_iam_access_analyzer/models/access_preview_request_list_access_preview_findings.py` |
| `ListAccessPreviewFindingsResponse` | `amazon_iam_access_analyzer/models/list_access_preview_findings_response.py` |
| `ListAccessPreviewFindingsErrorBody` | `amazon_iam_access_analyzer/errors/list_access_preview_findings_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.access_preview_api.list_access_previews

- **Route**: `GET /access-preview`
- **Auth**: `sigv4`
- **Signature**: `def list_access_previews(analyzer_arn: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_arn`
- **Params**: `analyzer_arn` — query `analyzerArn` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAccessPreviewsResponse`
- **Returns (raw)**: `ApiResult[ListAccessPreviewsResponse, ListAccessPreviewsErrorBody]`
- **Error**: `ListAccessPreviewsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAccessPreviewsResponse` | `amazon_iam_access_analyzer/models/list_access_previews_response.py` |
| `ListAccessPreviewsErrorBody` | `amazon_iam_access_analyzer/errors/list_access_previews_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

