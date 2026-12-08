<!-- Generated file — do not edit; regenerated with the SDK. -->

# Analyzer — operations

Accessor: `client.analyzer` · Source: `amazon_iam_access_analyzer/apis/analyzer.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.analyzer.create_analyzer

- **Route**: `PUT /analyzer`
- **Auth**: `sigv4`
- **Signature**: `def create_analyzer(*, body: AnalyzerRequest | AnalyzerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAnalyzerResponse`
- **Returns (raw)**: `ApiResult[CreateAnalyzerResponse, CreateAnalyzerErrorBody]`
- **Error**: `CreateAnalyzerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyzerRequest` | `amazon_iam_access_analyzer/models/analyzer_request.py` |
| `AnalyzerRequestDict` | `amazon_iam_access_analyzer/models/analyzer_request.py` |
| `CreateAnalyzerResponse` | `amazon_iam_access_analyzer/models/create_analyzer_response.py` |
| `CreateAnalyzerErrorBody` | `amazon_iam_access_analyzer/errors/create_analyzer_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.create_archive_rule

- **Route**: `PUT /analyzer/{analyzerName}/archive-rule`
- **Auth**: `sigv4`
- **Signature**: `def create_archive_rule(analyzer_name: str, *, body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CreateArchiveRuleErrorBody]`
- **Error**: `CreateArchiveRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyzerArchiveRuleRequest` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py` |
| `AnalyzerArchiveRuleRequestDict` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py` |
| `CreateArchiveRuleErrorBody` | `amazon_iam_access_analyzer/errors/create_archive_rule_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.delete_analyzer

- **Route**: `DELETE /analyzer/{analyzerName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_analyzer(analyzer_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAnalyzerErrorBody]`
- **Error**: `DeleteAnalyzerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnalyzerErrorBody` | `amazon_iam_access_analyzer/errors/delete_analyzer_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.delete_archive_rule

- **Route**: `DELETE /analyzer/{analyzerName}/archive-rule/{ruleName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_archive_rule(analyzer_name: str, rule_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`, `rule_name`
- **Params**: `analyzer_name` — path `analyzerName` · `rule_name` — path `ruleName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteArchiveRuleErrorBody]`
- **Error**: `DeleteArchiveRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteArchiveRuleErrorBody` | `amazon_iam_access_analyzer/errors/delete_archive_rule_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.get_analyzer

- **Route**: `GET /analyzer/{analyzerName}`
- **Auth**: `sigv4`
- **Signature**: `def get_analyzer(analyzer_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName`
- **Returns (parsed)**: `GetAnalyzerResponse`
- **Returns (raw)**: `ApiResult[GetAnalyzerResponse, GetAnalyzerErrorBody]`
- **Error**: `GetAnalyzerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAnalyzerResponse` | `amazon_iam_access_analyzer/models/get_analyzer_response.py` |
| `GetAnalyzerErrorBody` | `amazon_iam_access_analyzer/errors/get_analyzer_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.get_archive_rule

- **Route**: `GET /analyzer/{analyzerName}/archive-rule/{ruleName}`
- **Auth**: `sigv4`
- **Signature**: `def get_archive_rule(analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`, `rule_name`
- **Params**: `analyzer_name` — path `analyzerName` · `rule_name` — path `ruleName`
- **Returns (parsed)**: `GetArchiveRuleResponse`
- **Returns (raw)**: `ApiResult[GetArchiveRuleResponse, GetArchiveRuleErrorBody]`
- **Error**: `GetArchiveRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetArchiveRuleResponse` | `amazon_iam_access_analyzer/models/get_archive_rule_response.py` |
| `GetArchiveRuleErrorBody` | `amazon_iam_access_analyzer/errors/get_archive_rule_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.get_findings_statistics

- **Route**: `POST /analyzer/findings/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_findings_statistics(*, body: AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetFindingsStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]`
- **Error**: `GetFindingsStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyzerFindingsStatisticsRequest` | `amazon_iam_access_analyzer/models/analyzer_findings_statistics_request.py` |
| `AnalyzerFindingsStatisticsRequestDict` | `amazon_iam_access_analyzer/models/analyzer_findings_statistics_request.py` |
| `GetFindingsStatisticsResponse` | `amazon_iam_access_analyzer/models/get_findings_statistics_response.py` |
| `GetFindingsStatisticsErrorBody` | `amazon_iam_access_analyzer/errors/get_findings_statistics_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.list_analyzers

- **Route**: `GET /analyzer`
- **Auth**: `sigv4`
- **Signature**: `def list_analyzers(*, next_token: str | None = None, max_results: int | None = None, type_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `type_` — query `type`
- **Returns (parsed)**: `ListAnalyzersResponse`
- **Returns (raw)**: `ApiResult[ListAnalyzersResponse, ListAnalyzersErrorBody]`
- **Error**: `ListAnalyzersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAnalyzersResponse` | `amazon_iam_access_analyzer/models/list_analyzers_response.py` |
| `ListAnalyzersErrorBody` | `amazon_iam_access_analyzer/errors/list_analyzers_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.list_archive_rules

- **Route**: `GET /analyzer/{analyzerName}/archive-rule`
- **Auth**: `sigv4`
- **Signature**: `def list_archive_rules(analyzer_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListArchiveRulesResponse`
- **Returns (raw)**: `ApiResult[ListArchiveRulesResponse, ListArchiveRulesErrorBody]`
- **Error**: `ListArchiveRulesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListArchiveRulesResponse` | `amazon_iam_access_analyzer/models/list_archive_rules_response.py` |
| `ListArchiveRulesErrorBody` | `amazon_iam_access_analyzer/errors/list_archive_rules_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.update_analyzer

- **Route**: `PUT /analyzer/{analyzerName}`
- **Auth**: `sigv4`
- **Signature**: `def update_analyzer(analyzer_name: str, *, body: UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`
- **Params**: `analyzer_name` — path `analyzerName` · `body` — JSON body
- **Returns (parsed)**: `UpdateAnalyzerResponse`
- **Returns (raw)**: `ApiResult[UpdateAnalyzerResponse, UpdateAnalyzerErrorBody]`
- **Error**: `UpdateAnalyzerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateAnalyzerResponse` | `amazon_iam_access_analyzer/models/update_analyzer_response.py` |
| `UpdateAnalyzerResponseDict` | `amazon_iam_access_analyzer/models/update_analyzer_response.py` |
| `UpdateAnalyzerErrorBody` | `amazon_iam_access_analyzer/errors/update_analyzer_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.analyzer.update_archive_rule

- **Route**: `PUT /analyzer/{analyzerName}/archive-rule/{ruleName}`
- **Auth**: `sigv4`
- **Signature**: `def update_archive_rule(analyzer_name: str, rule_name: str, *, body: AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `analyzer_name`, `rule_name`
- **Params**: `analyzer_name` — path `analyzerName` · `rule_name` — path `ruleName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateArchiveRuleErrorBody]`
- **Error**: `UpdateArchiveRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyzerArchiveRuleRequestUpdateArchiveRule` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py` |
| `AnalyzerArchiveRuleRequestUpdateArchiveRuleDict` | `amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py` |
| `UpdateArchiveRuleErrorBody` | `amazon_iam_access_analyzer/errors/update_archive_rule_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_access_analyzer/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

