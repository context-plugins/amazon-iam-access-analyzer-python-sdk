<!-- Generated file — do not edit; regenerated with the SDK. -->

# Resource — operations

Accessor: `client.resource` · Source: `amazon_iam_access_analyzer/apis/resource.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource.start_resource_scan

- **Route**: `POST /resource/scan`
- **Auth**: `sigv4`
- **Signature**: `def start_resource_scan(*, body: ResourceScanRequest | ResourceScanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, StartResourceScanErrorBody]`
- **Error**: `StartResourceScanErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceScanRequest` | `amazon_iam_access_analyzer/models/resource_scan_request.py` |
| `ResourceScanRequestDict` | `amazon_iam_access_analyzer/models/resource_scan_request.py` |
| `StartResourceScanErrorBody` | `amazon_iam_access_analyzer/errors/start_resource_scan_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

