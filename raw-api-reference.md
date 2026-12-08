# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonIamAccessAnalyzerClient](amazon_iam_access_analyzer/client.py)

## AccessPreviewApi

> Source: [AccessPreviewApi](amazon_iam_access_analyzer/apis/access_preview_api.py)

<details>
<summary><code>def create_access_preview(*, body: AccessPreviewRequest | AccessPreviewRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAccessPreviewResponse, CreateAccessPreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an access preview that allows you to preview IAM Access Analyzer findings for your resource before deploying resource permissions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_preview_api.with_raw_response.create_access_preview()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAccessPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessPreviewErrorBody
```

**Async**

```python
result = await async_client.access_preview_api.with_raw_response.create_access_preview()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAccessPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessPreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccessPreviewRequest](amazon_iam_access_analyzer/models/access_preview_request.py) \| [AccessPreviewRequestDict](amazon_iam_access_analyzer/models/access_preview_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[CreateAccessPreviewResponse](amazon_iam_access_analyzer/models/create_access_preview_response.py), [CreateAccessPreviewErrorBody](amazon_iam_access_analyzer/errors/create_access_preview_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAccessPreviewResponse](amazon_iam_access_analyzer/models/create_access_preview_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAccessPreviewErrorBody](amazon_iam_access_analyzer/errors/create_access_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_preview(access_preview_id: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAccessPreviewResponse, GetAccessPreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an access preview for the specified analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_preview_api.with_raw_response.get_access_preview("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAccessPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPreviewErrorBody
```

**Async**

```python
result = await async_client.access_preview_api.with_raw_response.get_access_preview(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAccessPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>access_preview_id</code> | <code>str</code> | The unique ID for the access preview. |
| <code>analyzer_arn</code> | <code>str</code> | The ARN of the analyzer used to generate the access preview. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetAccessPreviewResponse](amazon_iam_access_analyzer/models/get_access_preview_response.py), [GetAccessPreviewErrorBody](amazon_iam_access_analyzer/errors/get_access_preview_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAccessPreviewResponse](amazon_iam_access_analyzer/models/get_access_preview_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAccessPreviewErrorBody](amazon_iam_access_analyzer/errors/get_access_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_access_preview_findings(access_preview_id: str, *, body: AccessPreviewRequestListAccessPreviewFindings | AccessPreviewRequestListAccessPreviewFindingsDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAccessPreviewFindingsResponse, ListAccessPreviewFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of access preview findings generated by the specified access preview.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_preview_api.with_raw_response.list_access_preview_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccessPreviewFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessPreviewFindingsErrorBody
```

**Async**

```python
result = await async_client.access_preview_api.with_raw_response.list_access_preview_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccessPreviewFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessPreviewFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>access_preview_id</code> | <code>str</code> | The unique ID for the access preview. |
| <code>body</code> | <code>[AccessPreviewRequestListAccessPreviewFindings](amazon_iam_access_analyzer/models/access_preview_request_list_access_preview_findings.py) \| [AccessPreviewRequestListAccessPreviewFindingsDict](amazon_iam_access_analyzer/models/access_preview_request_list_access_preview_findings.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListAccessPreviewFindingsResponse](amazon_iam_access_analyzer/models/list_access_preview_findings_response.py), [ListAccessPreviewFindingsErrorBody](amazon_iam_access_analyzer/errors/list_access_preview_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAccessPreviewFindingsResponse](amazon_iam_access_analyzer/models/list_access_preview_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAccessPreviewFindingsErrorBody](amazon_iam_access_analyzer/errors/list_access_preview_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_access_previews(analyzer_arn: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAccessPreviewsResponse, ListAccessPreviewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of access previews for the specified analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_preview_api.with_raw_response.list_access_previews("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccessPreviewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessPreviewsErrorBody
```

**Async**

```python
result = await async_client.access_preview_api.with_raw_response.list_access_previews("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccessPreviewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessPreviewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_arn</code> | <code>str</code> | The ARN of the analyzer used to generate the access preview. |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListAccessPreviewsResponse](amazon_iam_access_analyzer/models/list_access_previews_response.py), [ListAccessPreviewsErrorBody](amazon_iam_access_analyzer/errors/list_access_previews_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAccessPreviewsResponse](amazon_iam_access_analyzer/models/list_access_previews_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAccessPreviewsErrorBody](amazon_iam_access_analyzer/errors/list_access_previews_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AnalyzedResourceApi

> Source: [AnalyzedResourceApi](amazon_iam_access_analyzer/apis/analyzed_resource_api.py)

<details>
<summary><code>def get_analyzed_resource(analyzer_arn: str, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnalyzedResourceResponse, GetAnalyzedResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a resource that was analyzed. This action is supported only for external access analyzers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzed_resource_api.with_raw_response.get_analyzed_resource(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalyzedResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalyzedResourceErrorBody
```

**Async**

```python
result = await async_client.analyzed_resource_api.with_raw_response.get_analyzed_resource(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalyzedResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalyzedResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_arn</code> | <code>str</code> | The ARN of the analyzer to retrieve information from. |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to retrieve information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetAnalyzedResourceResponse](amazon_iam_access_analyzer/models/get_analyzed_resource_response.py), [GetAnalyzedResourceErrorBody](amazon_iam_access_analyzer/errors/get_analyzed_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnalyzedResourceResponse](amazon_iam_access_analyzer/models/get_analyzed_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnalyzedResourceErrorBody](amazon_iam_access_analyzer/errors/get_analyzed_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_analyzed_resources(*, body: AnalyzedResourceRequest | AnalyzedResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnalyzedResourcesResponse, ListAnalyzedResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of resources of the specified type that have been analyzed by the specified analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzed_resource_api.with_raw_response.list_analyzed_resources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalyzedResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalyzedResourcesErrorBody
```

**Async**

```python
result = await async_client.analyzed_resource_api.with_raw_response.list_analyzed_resources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalyzedResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalyzedResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AnalyzedResourceRequest](amazon_iam_access_analyzer/models/analyzed_resource_request.py) \| [AnalyzedResourceRequestDict](amazon_iam_access_analyzer/models/analyzed_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListAnalyzedResourcesResponse](amazon_iam_access_analyzer/models/list_analyzed_resources_response.py), [ListAnalyzedResourcesErrorBody](amazon_iam_access_analyzer/errors/list_analyzed_resources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnalyzedResourcesResponse](amazon_iam_access_analyzer/models/list_analyzed_resources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnalyzedResourcesErrorBody](amazon_iam_access_analyzer/errors/list_analyzed_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Analyzer

> Source: [Analyzer](amazon_iam_access_analyzer/apis/analyzer.py)

<details>
<summary><code>def create_analyzer(*, body: AnalyzerRequest | AnalyzerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAnalyzerResponse, CreateAnalyzerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an analyzer for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.create_analyzer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnalyzerErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.create_analyzer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnalyzerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AnalyzerRequest](amazon_iam_access_analyzer/models/analyzer_request.py) \| [AnalyzerRequestDict](amazon_iam_access_analyzer/models/analyzer_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[CreateAnalyzerResponse](amazon_iam_access_analyzer/models/create_analyzer_response.py), [CreateAnalyzerErrorBody](amazon_iam_access_analyzer/errors/create_analyzer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAnalyzerResponse](amazon_iam_access_analyzer/models/create_analyzer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAnalyzerErrorBody](amazon_iam_access_analyzer/errors/create_analyzer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_archive_rule(analyzer_name: str, *, body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, CreateArchiveRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an archive rule for the specified analyzer. Archive rules automatically archive new findings that meet the criteria you define when you create the rule. To learn about filter keys that you can use to create an archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.create_archive_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateArchiveRuleErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.create_archive_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateArchiveRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the created analyzer. |
| <code>body</code> | <code>[AnalyzerArchiveRuleRequest](amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py) \| [AnalyzerArchiveRuleRequestDict](amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [CreateArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/create_archive_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[CreateArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/create_archive_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_analyzer(analyzer_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAnalyzerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified analyzer. When you delete an analyzer, IAM Access Analyzer is disabled for the account or organization in the current or specific Region. All findings that were generated by the analyzer are deleted. You cannot undo this action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.delete_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnalyzerErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.delete_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnalyzerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to delete. |
| <code>client_token</code> | <code>str \| None</code> | A client token.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [DeleteAnalyzerErrorBody](amazon_iam_access_analyzer/errors/delete_analyzer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAnalyzerErrorBody](amazon_iam_access_analyzer/errors/delete_analyzer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_archive_rule(analyzer_name: str, rule_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteArchiveRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified archive rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.delete_archive_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteArchiveRuleErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.delete_archive_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteArchiveRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer that associated with the archive rule to delete. |
| <code>rule_name</code> | <code>str</code> | The name of the rule to delete. |
| <code>client_token</code> | <code>str \| None</code> | A client token.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [DeleteArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/delete_archive_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/delete_archive_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_analyzer(analyzer_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnalyzerResponse, GetAnalyzerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.get_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalyzerErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.get_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalyzerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer retrieved. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetAnalyzerResponse](amazon_iam_access_analyzer/models/get_analyzer_response.py), [GetAnalyzerErrorBody](amazon_iam_access_analyzer/errors/get_analyzer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnalyzerResponse](amazon_iam_access_analyzer/models/get_analyzer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnalyzerErrorBody](amazon_iam_access_analyzer/errors/get_analyzer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_archive_rule(analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetArchiveRuleResponse, GetArchiveRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an archive rule. To learn about filter keys that you can use to create an archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.get_archive_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetArchiveRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetArchiveRuleErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.get_archive_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetArchiveRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetArchiveRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to retrieve rules from. |
| <code>rule_name</code> | <code>str</code> | The name of the rule to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetArchiveRuleResponse](amazon_iam_access_analyzer/models/get_archive_rule_response.py), [GetArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/get_archive_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetArchiveRuleResponse](amazon_iam_access_analyzer/models/get_archive_rule_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/get_archive_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings_statistics(*, body: AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of aggregated finding statistics for an external access or unused access analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.get_findings_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsStatisticsErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.get_findings_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AnalyzerFindingsStatisticsRequest](amazon_iam_access_analyzer/models/analyzer_findings_statistics_request.py) \| [AnalyzerFindingsStatisticsRequestDict](amazon_iam_access_analyzer/models/analyzer_findings_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetFindingsStatisticsResponse](amazon_iam_access_analyzer/models/get_findings_statistics_response.py), [GetFindingsStatisticsErrorBody](amazon_iam_access_analyzer/errors/get_findings_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsStatisticsResponse](amazon_iam_access_analyzer/models/get_findings_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsStatisticsErrorBody](amazon_iam_access_analyzer/errors/get_findings_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_analyzers(*, next_token: str | None = None, max_results: int | None = None, type_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnalyzersResponse, ListAnalyzersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of analyzers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.list_analyzers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalyzersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalyzersErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.list_analyzers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalyzersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalyzersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>type_</code> | <code>str \| None</code> | The type of analyzer.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListAnalyzersResponse](amazon_iam_access_analyzer/models/list_analyzers_response.py), [ListAnalyzersErrorBody](amazon_iam_access_analyzer/errors/list_analyzers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnalyzersResponse](amazon_iam_access_analyzer/models/list_analyzers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnalyzersErrorBody](amazon_iam_access_analyzer/errors/list_analyzers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_archive_rules(analyzer_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListArchiveRulesResponse, ListArchiveRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of archive rules created for the specified analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.list_archive_rules("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListArchiveRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArchiveRulesErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.list_archive_rules("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListArchiveRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArchiveRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to retrieve rules from. |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListArchiveRulesResponse](amazon_iam_access_analyzer/models/list_archive_rules_response.py), [ListArchiveRulesErrorBody](amazon_iam_access_analyzer/errors/list_archive_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListArchiveRulesResponse](amazon_iam_access_analyzer/models/list_archive_rules_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListArchiveRulesErrorBody](amazon_iam_access_analyzer/errors/list_archive_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_analyzer(analyzer_name: str, *, body: UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAnalyzerResponse, UpdateAnalyzerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the configuration of an existing analyzer. This action is not supported for external access analyzers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.update_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnalyzerErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.update_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnalyzerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to modify. |
| <code>body</code> | <code>[UpdateAnalyzerResponse](amazon_iam_access_analyzer/models/update_analyzer_response.py) \| [UpdateAnalyzerResponseDict](amazon_iam_access_analyzer/models/update_analyzer_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[UpdateAnalyzerResponse](amazon_iam_access_analyzer/models/update_analyzer_response.py), [UpdateAnalyzerErrorBody](amazon_iam_access_analyzer/errors/update_analyzer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAnalyzerResponse](amazon_iam_access_analyzer/models/update_analyzer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAnalyzerErrorBody](amazon_iam_access_analyzer/errors/update_analyzer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_archive_rule(analyzer_name: str, rule_name: str, *, body: AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateArchiveRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the criteria and values for the specified archive rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analyzer.with_raw_response.update_archive_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateArchiveRuleErrorBody
```

**Async**

```python
result = await async_client.analyzer.with_raw_response.update_archive_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateArchiveRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to update the archive rules for. |
| <code>rule_name</code> | <code>str</code> | The name of the rule to update. |
| <code>body</code> | <code>[AnalyzerArchiveRuleRequestUpdateArchiveRule](amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py) \| [AnalyzerArchiveRuleRequestUpdateArchiveRuleDict](amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [UpdateArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/update_archive_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/update_archive_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ArchiveRule

> Source: [ArchiveRule](amazon_iam_access_analyzer/apis/archive_rule.py)

<details>
<summary><code>def apply_archive_rule(*, body: ArchiveRuleRequest | ArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, ApplyArchiveRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retroactively applies the archive rule to existing findings that meet the archive rule criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archive_rule.with_raw_response.apply_archive_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyArchiveRuleErrorBody
```

**Async**

```python
result = await async_client.archive_rule.with_raw_response.apply_archive_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyArchiveRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ArchiveRuleRequest](amazon_iam_access_analyzer/models/archive_rule_request.py) \| [ArchiveRuleRequestDict](amazon_iam_access_analyzer/models/archive_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [ApplyArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/apply_archive_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[ApplyArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/apply_archive_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_archive_rule2(analyzer_name: str, *, body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, CreateArchiveRule2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an archive rule for the specified analyzer. Archive rules automatically archive new findings that meet the criteria you define when you create the rule. To learn about filter keys that you can use to create an archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archive_rule.with_raw_response.create_archive_rule2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateArchiveRule2ErrorBody
```

**Async**

```python
result = await async_client.archive_rule.with_raw_response.create_archive_rule2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateArchiveRule2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the created analyzer. |
| <code>body</code> | <code>[AnalyzerArchiveRuleRequest](amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py) \| [AnalyzerArchiveRuleRequestDict](amazon_iam_access_analyzer/models/analyzer_archive_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [CreateArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/create_archive_rule2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[CreateArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/create_archive_rule2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_archive_rule2(analyzer_name: str, rule_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteArchiveRule2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified archive rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archive_rule.with_raw_response.delete_archive_rule2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteArchiveRule2ErrorBody
```

**Async**

```python
result = await async_client.archive_rule.with_raw_response.delete_archive_rule2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteArchiveRule2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer that associated with the archive rule to delete. |
| <code>rule_name</code> | <code>str</code> | The name of the rule to delete. |
| <code>client_token</code> | <code>str \| None</code> | A client token.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [DeleteArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/delete_archive_rule2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/delete_archive_rule2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_archive_rule2(analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetArchiveRuleResponse, GetArchiveRule2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an archive rule. To learn about filter keys that you can use to create an archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archive_rule.with_raw_response.get_archive_rule2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetArchiveRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetArchiveRule2ErrorBody
```

**Async**

```python
result = await async_client.archive_rule.with_raw_response.get_archive_rule2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetArchiveRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetArchiveRule2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to retrieve rules from. |
| <code>rule_name</code> | <code>str</code> | The name of the rule to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetArchiveRuleResponse](amazon_iam_access_analyzer/models/get_archive_rule_response.py), [GetArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/get_archive_rule2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetArchiveRuleResponse](amazon_iam_access_analyzer/models/get_archive_rule_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/get_archive_rule2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_archive_rules2(analyzer_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListArchiveRulesResponse, ListArchiveRules2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of archive rules created for the specified analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archive_rule.with_raw_response.list_archive_rules2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListArchiveRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArchiveRules2ErrorBody
```

**Async**

```python
result = await async_client.archive_rule.with_raw_response.list_archive_rules2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListArchiveRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArchiveRules2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to retrieve rules from. |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListArchiveRulesResponse](amazon_iam_access_analyzer/models/list_archive_rules_response.py), [ListArchiveRules2ErrorBody](amazon_iam_access_analyzer/errors/list_archive_rules2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListArchiveRulesResponse](amazon_iam_access_analyzer/models/list_archive_rules_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListArchiveRules2ErrorBody](amazon_iam_access_analyzer/errors/list_archive_rules2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_archive_rule2(analyzer_name: str, rule_name: str, *, body: AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateArchiveRule2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the criteria and values for the specified archive rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archive_rule.with_raw_response.update_archive_rule2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateArchiveRule2ErrorBody
```

**Async**

```python
result = await async_client.archive_rule.with_raw_response.update_archive_rule2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateArchiveRule2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the analyzer to update the archive rules for. |
| <code>rule_name</code> | <code>str</code> | The name of the rule to update. |
| <code>body</code> | <code>[AnalyzerArchiveRuleRequestUpdateArchiveRule](amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py) \| [AnalyzerArchiveRuleRequestUpdateArchiveRuleDict](amazon_iam_access_analyzer/models/analyzer_archive_rule_request_update_archive_rule.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [UpdateArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/update_archive_rule2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/update_archive_rule2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FindingApi

> Source: [FindingApi](amazon_iam_access_analyzer/apis/finding_api.py)

<details>
<summary><code>def get_finding(id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingResponse, GetFindingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified finding. GetFinding and GetFindingV2 both use access-analyzer:GetFinding in the Action element of an IAM policy statement. You must have permission to perform the access-analyzer:GetFinding action. GetFinding is supported only for external access analyzers. You must use GetFindingV2 for internal and unused access analyzers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.finding_api.with_raw_response.get_finding("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingErrorBody
```

**Async**

```python
result = await async_client.finding_api.with_raw_response.get_finding("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the finding to retrieve. |
| <code>analyzer_arn</code> | <code>str</code> | The ARN of the analyzer that generated the finding. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetFindingResponse](amazon_iam_access_analyzer/models/get_finding_response.py), [GetFindingErrorBody](amazon_iam_access_analyzer/errors/get_finding_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingResponse](amazon_iam_access_analyzer/models/get_finding_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingErrorBody](amazon_iam_access_analyzer/errors/get_finding_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings(*, body: FindingRequest | FindingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use access-analyzer:ListFindings in the Action element of an IAM policy statement. You must have permission to perform the access-analyzer:ListFindings action. To learn about filter keys that you can use to retrieve a list of findings, see IAM Access Analyzer filter keys in the IAM User Guide. ListFindings is supported only for external access analyzers. You must use ListFindingsV2 for internal and unused access analyzers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.finding_api.with_raw_response.list_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

**Async**

```python
result = await async_client.finding_api.with_raw_response.list_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingRequest](amazon_iam_access_analyzer/models/finding_request.py) \| [FindingRequestDict](amazon_iam_access_analyzer/models/finding_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListFindingsResponse](amazon_iam_access_analyzer/models/list_findings_response.py), [ListFindingsErrorBody](amazon_iam_access_analyzer/errors/list_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsResponse](amazon_iam_access_analyzer/models/list_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingsErrorBody](amazon_iam_access_analyzer/errors/list_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_findings(*, body: FindingRequestUpdateFindings | FindingRequestUpdateFindingsDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status for the specified findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.finding_api.with_raw_response.update_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsErrorBody
```

**Async**

```python
result = await async_client.finding_api.with_raw_response.update_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingRequestUpdateFindings](amazon_iam_access_analyzer/models/finding_request_update_findings.py) \| [FindingRequestUpdateFindingsDict](amazon_iam_access_analyzer/models/finding_request_update_findings.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [UpdateFindingsErrorBody](amazon_iam_access_analyzer/errors/update_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFindingsErrorBody](amazon_iam_access_analyzer/errors/update_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_iam_access_analyzer/apis/operations.py)

<details>
<summary><code>def create_service_linked_analyzer(*, body: ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateServiceLinkedAnalyzerResponse, CreateServiceLinkedAnalyzerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a service-linked analyzer managed by an Amazon Web Services service. This operation can only be invoked by authorized Amazon Web Services services. Direct customer invocation returns AccessDeniedException. Service-linked analyzers enable Amazon Web Services services to create and manage analyzers on behalf of customers. The lifecycle of these analyzers is managed by the calling service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_service_linked_analyzer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateServiceLinkedAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceLinkedAnalyzerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_service_linked_analyzer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateServiceLinkedAnalyzerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceLinkedAnalyzerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ServiceLinkedAnalyzerRequest](amazon_iam_access_analyzer/models/service_linked_analyzer_request.py) \| [ServiceLinkedAnalyzerRequestDict](amazon_iam_access_analyzer/models/service_linked_analyzer_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[CreateServiceLinkedAnalyzerResponse](amazon_iam_access_analyzer/models/create_service_linked_analyzer_response.py), [CreateServiceLinkedAnalyzerErrorBody](amazon_iam_access_analyzer/errors/create_service_linked_analyzer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateServiceLinkedAnalyzerResponse](amazon_iam_access_analyzer/models/create_service_linked_analyzer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateServiceLinkedAnalyzerErrorBody](amazon_iam_access_analyzer/errors/create_service_linked_analyzer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_service_linked_analyzer(analyzer_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteServiceLinkedAnalyzerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a service-linked analyzer. This operation can be invoked by both authorized Amazon Web Services services and customers. When invoked by a customer, IAM Access Analyzer performs a callback to the managing service to verify whether the analyzer is still in use and can be deleted. If the service indicates the analyzer is still in use, the deletion is rejected with ConflictException.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_service_linked_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLinkedAnalyzerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_service_linked_analyzer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLinkedAnalyzerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>analyzer_name</code> | <code>str</code> | The name of the service-linked analyzer to delete. Service-linked analyzer names follow the format _AccessAnalyzerFor{ServiceName}-{Id}. |
| <code>client_token</code> | <code>str \| None</code> | A client token.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [DeleteServiceLinkedAnalyzerErrorBody](amazon_iam_access_analyzer/errors/delete_service_linked_analyzer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteServiceLinkedAnalyzerErrorBody](amazon_iam_access_analyzer/errors/delete_service_linked_analyzer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_finding_recommendation(id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, GenerateFindingRecommendationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a recommendation for an unused permissions finding.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_finding_recommendation(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateFindingRecommendationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_finding_recommendation(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateFindingRecommendationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique ID for the finding recommendation. |
| <code>analyzer_arn</code> | <code>str</code> | The ARN of the analyzer used to generate the finding recommendation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [GenerateFindingRecommendationErrorBody](amazon_iam_access_analyzer/errors/generate_finding_recommendation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[GenerateFindingRecommendationErrorBody](amazon_iam_access_analyzer/errors/generate_finding_recommendation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_finding_recommendation(id_: str, analyzer_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingRecommendationResponse, GetFindingRecommendationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a finding recommendation for the specified analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_finding_recommendation("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingRecommendationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingRecommendationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_finding_recommendation(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingRecommendationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingRecommendationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique ID for the finding recommendation. |
| <code>analyzer_arn</code> | <code>str</code> | The ARN of the analyzer used to generate the finding recommendation. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetFindingRecommendationResponse](amazon_iam_access_analyzer/models/get_finding_recommendation_response.py), [GetFindingRecommendationErrorBody](amazon_iam_access_analyzer/errors/get_finding_recommendation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingRecommendationResponse](amazon_iam_access_analyzer/models/get_finding_recommendation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingRecommendationErrorBody](amazon_iam_access_analyzer/errors/get_finding_recommendation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_finding_v2(id_: str, analyzer_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingV2Response, GetFindingV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified finding. GetFinding and GetFindingV2 both use access-analyzer:GetFinding in the Action element of an IAM policy statement. You must have permission to perform the access-analyzer:GetFinding action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_finding_v2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingV2Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingV2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_finding_v2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingV2Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the finding to retrieve. |
| <code>analyzer_arn</code> | <code>str</code> | The ARN of the analyzer that generated the finding. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetFindingV2Response](amazon_iam_access_analyzer/models/get_finding_v2_response.py), [GetFindingV2ErrorBody](amazon_iam_access_analyzer/errors/get_finding_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingV2Response](amazon_iam_access_analyzer/models/get_finding_v2_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingV2ErrorBody](amazon_iam_access_analyzer/errors/get_finding_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings_v2(*, body: Findingv2Request | Findingv2RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsV2Response, ListFindingsV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use access-analyzer:ListFindings in the Action element of an IAM policy statement. You must have permission to perform the access-analyzer:ListFindings action. To learn about filter keys that you can use to retrieve a list of findings, see IAM Access Analyzer filter keys in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_findings_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsV2Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsV2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_findings_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsV2Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Findingv2Request](amazon_iam_access_analyzer/models/findingv2_request.py) \| [Findingv2RequestDict](amazon_iam_access_analyzer/models/findingv2_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListFindingsV2Response](amazon_iam_access_analyzer/models/list_findings_v2_response.py), [ListFindingsV2ErrorBody](amazon_iam_access_analyzer/errors/list_findings_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsV2Response](amazon_iam_access_analyzer/models/list_findings_v2_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingsV2ErrorBody](amazon_iam_access_analyzer/errors/list_findings_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policy

> Source: [Policy](amazon_iam_access_analyzer/apis/policy.py)

<details>
<summary><code>def cancel_policy_generation(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelPolicyGenerationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the requested policy generation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.cancel_policy_generation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelPolicyGenerationErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.cancel_policy_generation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelPolicyGenerationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the policy generation request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelPolicyGenerationErrorBody](amazon_iam_access_analyzer/errors/cancel_policy_generation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelPolicyGenerationErrorBody](amazon_iam_access_analyzer/errors/cancel_policy_generation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def check_access_not_granted(*, body: PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CheckAccessNotGrantedResponse, CheckAccessNotGrantedErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks whether the specified access isn't allowed by a policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.check_access_not_granted(
    body=PolicyCheckAccessNotGrantedRequest(
        policy_document="{\"Version\":\"2012-10-17\",\"Id\":\"123\",\"Statement\":[{\"Sid\":\"AllowJohnDoe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:user/JohnDoe\"},\"Action\":\"s3:GetObject\",\"Resource\":\"*\"}]}",
        access=[Access(actions=["s3:PutObject"])],
        policy_type="RESOURCE_POLICY",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckAccessNotGrantedResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckAccessNotGrantedErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.check_access_not_granted(
    body=PolicyCheckAccessNotGrantedRequest(
        policy_document="{\"Version\":\"2012-10-17\",\"Id\":\"123\",\"Statement\":[{\"Sid\":\"AllowJohnDoe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:user/JohnDoe\"},\"Action\":\"s3:GetObject\",\"Resource\":\"*\"}]}",
        access=[Access(actions=["s3:PutObject"])],
        policy_type="RESOURCE_POLICY",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckAccessNotGrantedResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckAccessNotGrantedErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PolicyCheckAccessNotGrantedRequest](amazon_iam_access_analyzer/models/policy_check_access_not_granted_request.py) \| [PolicyCheckAccessNotGrantedRequestDict](amazon_iam_access_analyzer/models/policy_check_access_not_granted_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[CheckAccessNotGrantedResponse](amazon_iam_access_analyzer/models/check_access_not_granted_response.py), [CheckAccessNotGrantedErrorBody](amazon_iam_access_analyzer/errors/check_access_not_granted_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CheckAccessNotGrantedResponse](amazon_iam_access_analyzer/models/check_access_not_granted_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CheckAccessNotGrantedErrorBody](amazon_iam_access_analyzer/errors/check_access_not_granted_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidParameterException](amazon_iam_access_analyzer/models/invalid_parameter_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 422 | <code>[UnprocessableEntityException](amazon_iam_access_analyzer/models/unprocessable_entity_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def check_no_new_access(*, body: PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CheckNoNewAccessResponse, CheckNoNewAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks whether new access is allowed for an updated policy when compared to the existing policy. You can find examples for reference policies and learn how to set up and run a custom policy check for new access in the IAM Access Analyzer custom policy checks samples repository on GitHub. The reference policies in this repository are meant to be passed to the existingPolicyDocument request parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.check_no_new_access()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckNoNewAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckNoNewAccessErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.check_no_new_access()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckNoNewAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckNoNewAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PolicyCheckNoNewAccessRequest](amazon_iam_access_analyzer/models/policy_check_no_new_access_request.py) \| [PolicyCheckNoNewAccessRequestDict](amazon_iam_access_analyzer/models/policy_check_no_new_access_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[CheckNoNewAccessResponse](amazon_iam_access_analyzer/models/check_no_new_access_response.py), [CheckNoNewAccessErrorBody](amazon_iam_access_analyzer/errors/check_no_new_access_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CheckNoNewAccessResponse](amazon_iam_access_analyzer/models/check_no_new_access_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CheckNoNewAccessErrorBody](amazon_iam_access_analyzer/errors/check_no_new_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidParameterException](amazon_iam_access_analyzer/models/invalid_parameter_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 422 | <code>[UnprocessableEntityException](amazon_iam_access_analyzer/models/unprocessable_entity_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def check_no_public_access(*, body: PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CheckNoPublicAccessResponse, CheckNoPublicAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks whether a resource policy can grant public access to the specified resource type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.check_no_public_access(
    body=PolicyCheckNoPublicAccessRequest(
        policy_document="{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Bob\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::111122223333:user/JohnDoe\"},\"Action\":[\"s3:GetObject\"]}]}",
        resource_type="AWS::S3::Bucket",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckNoPublicAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckNoPublicAccessErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.check_no_public_access(
    body=PolicyCheckNoPublicAccessRequest(
        policy_document="{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Bob\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::111122223333:user/JohnDoe\"},\"Action\":[\"s3:GetObject\"]}]}",
        resource_type="AWS::S3::Bucket",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CheckNoPublicAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckNoPublicAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PolicyCheckNoPublicAccessRequest](amazon_iam_access_analyzer/models/policy_check_no_public_access_request.py) \| [PolicyCheckNoPublicAccessRequestDict](amazon_iam_access_analyzer/models/policy_check_no_public_access_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[CheckNoPublicAccessResponse](amazon_iam_access_analyzer/models/check_no_public_access_response.py), [CheckNoPublicAccessErrorBody](amazon_iam_access_analyzer/errors/check_no_public_access_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CheckNoPublicAccessResponse](amazon_iam_access_analyzer/models/check_no_public_access_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CheckNoPublicAccessErrorBody](amazon_iam_access_analyzer/errors/check_no_public_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidParameterException](amazon_iam_access_analyzer/models/invalid_parameter_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 422 | <code>[UnprocessableEntityException](amazon_iam_access_analyzer/models/unprocessable_entity_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_generated_policy(job_id: str, *, include_resource_placeholders: bool | None = None, include_service_level_template: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGeneratedPolicyResponse, GetGeneratedPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the policy that was generated using StartPolicyGeneration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.get_generated_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGeneratedPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGeneratedPolicyErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.get_generated_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGeneratedPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGeneratedPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the policy generation request. |
| <code>include_resource_placeholders</code> | <code>bool \| None</code> | The level of detail that you want to generate. You can specify whether to generate policies with placeholders for resource ARNs for actions that support resource level granularity in policies. For example, in the resource section of a policy, you can receive a placeholder such as "Resource":"arn:aws:s3:::${BucketName}" instead of "*".<br>**Default**: <code>None</code> |
| <code>include_service_level_template</code> | <code>bool \| None</code> | The level of detail that you want to generate. You can specify whether to generate service-level policies. IAM Access Analyzer uses iam:servicelastaccessed to identify services that have been used recently to create this service-level template.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[GetGeneratedPolicyResponse](amazon_iam_access_analyzer/models/get_generated_policy_response.py), [GetGeneratedPolicyErrorBody](amazon_iam_access_analyzer/errors/get_generated_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGeneratedPolicyResponse](amazon_iam_access_analyzer/models/get_generated_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGeneratedPolicyErrorBody](amazon_iam_access_analyzer/errors/get_generated_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policy_generations(*, principal_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPolicyGenerationsResponse, ListPolicyGenerationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the policy generations requested in the last seven days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.list_policy_generations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyGenerationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyGenerationsErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.list_policy_generations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyGenerationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyGenerationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>principal_arn</code> | <code>str \| None</code> | The ARN of the IAM entity (user or role) for which you are generating a policy. Use this with ListGeneratedPolicies to filter the results to only include results for a specific principal.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListPolicyGenerationsResponse](amazon_iam_access_analyzer/models/list_policy_generations_response.py), [ListPolicyGenerationsErrorBody](amazon_iam_access_analyzer/errors/list_policy_generations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPolicyGenerationsResponse](amazon_iam_access_analyzer/models/list_policy_generations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPolicyGenerationsErrorBody](amazon_iam_access_analyzer/errors/list_policy_generations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_policy_generation(*, body: PolicyGenerationRequest | PolicyGenerationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartPolicyGenerationResponse, StartPolicyGenerationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the policy generation request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.start_policy_generation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartPolicyGenerationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPolicyGenerationErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.start_policy_generation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartPolicyGenerationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPolicyGenerationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PolicyGenerationRequest](amazon_iam_access_analyzer/models/policy_generation_request.py) \| [PolicyGenerationRequestDict](amazon_iam_access_analyzer/models/policy_generation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[StartPolicyGenerationResponse](amazon_iam_access_analyzer/models/start_policy_generation_response.py), [StartPolicyGenerationErrorBody](amazon_iam_access_analyzer/errors/start_policy_generation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartPolicyGenerationResponse](amazon_iam_access_analyzer/models/start_policy_generation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartPolicyGenerationErrorBody](amazon_iam_access_analyzer/errors/start_policy_generation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iam_access_analyzer/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_policy(*, max_results: int | None = None, next_token: str | None = None, body: PolicyValidationRequest | PolicyValidationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ValidatePolicyResponse, ValidatePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests the validation of a policy and returns a list of findings. The findings help you identify issues and provide actionable recommendations to resolve the issue and enable you to author functional policies that meet security best practices.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.validate_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ValidatePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePolicyErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.validate_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ValidatePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token used for pagination of results returned.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PolicyValidationRequest](amazon_iam_access_analyzer/models/policy_validation_request.py) \| [PolicyValidationRequestDict](amazon_iam_access_analyzer/models/policy_validation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ValidatePolicyResponse](amazon_iam_access_analyzer/models/validate_policy_response.py), [ValidatePolicyErrorBody](amazon_iam_access_analyzer/errors/validate_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ValidatePolicyResponse](amazon_iam_access_analyzer/models/validate_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ValidatePolicyErrorBody](amazon_iam_access_analyzer/errors/validate_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Resource

> Source: [Resource](amazon_iam_access_analyzer/apis/resource.py)

<details>
<summary><code>def start_resource_scan(*, body: ResourceScanRequest | ResourceScanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, StartResourceScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Immediately starts a scan of the policies applied to the specified resource. This action is supported only for external access analyzers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource.with_raw_response.start_resource_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceScanErrorBody
```

**Async**

```python
result = await async_client.resource.with_raw_response.start_resource_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResourceScanRequest](amazon_iam_access_analyzer/models/resource_scan_request.py) \| [ResourceScanRequestDict](amazon_iam_access_analyzer/models/resource_scan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;str, [StartResourceScanErrorBody](amazon_iam_access_analyzer/errors/start_resource_scan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[StartResourceScanErrorBody](amazon_iam_access_analyzer/errors/start_resource_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_iam_access_analyzer/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of tags applied to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to retrieve tags from. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;[ListTagsForResourceResponse](amazon_iam_access_analyzer/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_iam_access_analyzer/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_iam_access_analyzer/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_iam_access_analyzer/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a tag to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to add the tag to. |
| <code>body</code> | <code>[TagsRequest](amazon_iam_access_analyzer/models/tags_request.py) \| [TagsRequestDict](amazon_iam_access_analyzer/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_iam_access_analyzer/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_iam_access_analyzer/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to remove the tag from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The key for the tag to add. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_access_analyzer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam_access_analyzer/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_iam_access_analyzer/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_iam_access_analyzer/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam_access_analyzer/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam_access_analyzer/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_access_analyzer/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iam_access_analyzer/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iam_access_analyzer/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_access_analyzer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

