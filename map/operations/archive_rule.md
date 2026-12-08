<!-- Generated file — do not edit; regenerated with the SDK. -->

# ArchiveRule — operations

Accessor: `client.archive_rule` · Source: `amazon_iam_access_analyzer/apis/archive_rule.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.archive_rule.apply_archive_rule

- **Route**: `PUT /archive-rule`
- **Auth**: `sigv4`
- **Signature**: `def apply_archive_rule(*, body: ArchiveRuleRequest | ArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ApplyArchiveRuleErrorBody]`
- **Error**: `ApplyArchiveRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArchiveRuleRequest` | `amazon_iam_access_analyzer/models/archive_rule_request.py` |
| `ArchiveRuleRequestDict` | `amazon_iam_access_analyzer/models/archive_rule_request.py` |
| `ApplyArchiveRuleErrorBody` | `amazon_iam_access_analyzer/errors/apply_archive_rule_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.archive_rule.create_archive_rule2

- **Route**: `PUT /analyzer/{analyzerName}/archive-rule`
- **Auth**: `sigv4`
- **Signature**: `def create_archive_rule2(analyzer_name: str, *, body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CreateArchiveRule2ErrorBody]`
- **Error**: `CreateArchiveRule2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyzerArchiveRuleRequest` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py` |
| `AnalyzerArchiveRuleRequestDict` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py` |
| `CreateArchiveRule2ErrorBody` | `amazon_iam_access_analyzer/errors/create_archive_rule2_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.archive_rule.delete_archive_rule2

- **Route**: `DELETE /analyzer/{analyzerName}/archive-rule/{ruleName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_archive_rule2(analyzer_name: str, rule_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`, `rule_name`
- **Params**: `analyzer_name` — path `analyzerName` · `rule_name` — path `ruleName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteArchiveRule2ErrorBody]`
- **Error**: `DeleteArchiveRule2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteArchiveRule2ErrorBody` | `amazon_iam_access_analyzer/errors/delete_archive_rule2_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.archive_rule.get_archive_rule2

- **Route**: `GET /analyzer/{analyzerName}/archive-rule/{ruleName}`
- **Auth**: `sigv4`
- **Signature**: `def get_archive_rule2(analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`, `rule_name`
- **Params**: `analyzer_name` — path `analyzerName` · `rule_name` — path `ruleName`
- **Returns (parsed)**: `GetArchiveRuleResponse`
- **Returns (raw)**: `ApiResult[GetArchiveRuleResponse, GetArchiveRule2ErrorBody]`
- **Error**: `GetArchiveRule2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetArchiveRuleResponse` | `amazon_iam_access_analyzer/models/get_archive_rule_response.py` |
| `GetArchiveRule2ErrorBody` | `amazon_iam_access_analyzer/errors/get_archive_rule2_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.archive_rule.list_archive_rules2

- **Route**: `GET /analyzer/{analyzerName}/archive-rule`
- **Auth**: `sigv4`
- **Signature**: `def list_archive_rules2(analyzer_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListArchiveRulesResponse`
- **Returns (raw)**: `ApiResult[ListArchiveRulesResponse, ListArchiveRules2ErrorBody]`
- **Error**: `ListArchiveRules2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListArchiveRulesResponse` | `amazon_iam_access_analyzer/models/list_archive_rules_response.py` |
| `ListArchiveRules2ErrorBody` | `amazon_iam_access_analyzer/errors/list_archive_rules2_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.archive_rule.update_archive_rule2

- **Route**: `PUT /analyzer/{analyzerName}/archive-rule/{ruleName}`
- **Auth**: `sigv4`
- **Signature**: `def update_archive_rule2(analyzer_name: str, rule_name: str, *, body: AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`, `rule_name`
- **Params**: `analyzer_name` — path `analyzerName` · `rule_name` — path `ruleName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateArchiveRule2ErrorBody]`
- **Error**: `UpdateArchiveRule2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyzerArchiveRuleRequestUpdateArchiveRule` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py` |
| `AnalyzerArchiveRuleRequestUpdateArchiveRuleDict` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py` |
| `UpdateArchiveRule2ErrorBody` | `amazon_iam_access_analyzer/errors/update_archive_rule2_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

