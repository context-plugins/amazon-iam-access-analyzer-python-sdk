<!-- Generated file — do not edit; regenerated with the SDK. -->

# FindingApi — operations

Accessor: `client.finding_api` · Source: `amazon_iam_access_analyzer/apis/finding_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.finding_api.get_finding

- **Route**: `GET /finding/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_finding(id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `analyzer_arn`
- **Params**: `id_` — path `id` · `analyzer_arn` — query `analyzerArn`
- **Returns (parsed)**: `GetFindingResponse`
- **Returns (raw)**: `ApiResult[GetFindingResponse, GetFindingErrorBody]`
- **Error**: `GetFindingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFindingResponse` | `amazon_iam_access_analyzer/models/get_finding_response.py` |
| `GetFindingErrorBody` | `amazon_iam_access_analyzer/errors/get_finding_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.finding_api.list_findings

- **Route**: `POST /finding`
- **Auth**: `sigv4`
- **Signature**: `def list_findings(*, body: FindingRequest | FindingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFindingsResponse`
- **Returns (raw)**: `ApiResult[ListFindingsResponse, ListFindingsErrorBody]`
- **Error**: `ListFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingRequest` | `amazon_iam_access_analyzer/models/finding_request.py` |
| `FindingRequestDict` | `amazon_iam_access_analyzer/models/finding_request.py` |
| `ListFindingsResponse` | `amazon_iam_access_analyzer/models/list_findings_response.py` |
| `ListFindingsErrorBody` | `amazon_iam_access_analyzer/errors/list_findings_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.finding_api.update_findings

- **Route**: `PUT /finding`
- **Auth**: `sigv4`
- **Signature**: `def update_findings(*, body: FindingRequestUpdateFindings | FindingRequestUpdateFindingsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateFindingsErrorBody]`
- **Error**: `UpdateFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingRequestUpdateFindings` | `amazon_iam_access_analyzer/models/finding_request_update_findings.py` |
| `FindingRequestUpdateFindingsDict` | `amazon_iam_access_analyzer/models/finding_request_update_findings.py` |
| `UpdateFindingsErrorBody` | `amazon_iam_access_analyzer/errors/update_findings_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

