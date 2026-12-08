# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonIamAccessAnalyzerClient](amazon_iam_access_analyzer/client.py)

## AccessPreviewApi

> Source: [AccessPreviewApi](amazon_iam_access_analyzer/apis/access_preview_api.py)

<details>
<summary><code>def create_access_preview(*, body: AccessPreviewRequest | AccessPreviewRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAccessPreviewResponse</code></summary>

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
try:
    response = client.access_preview_api.create_access_preview()
    # TODO: Handle 'response' of type CreateAccessPreviewResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAccessPreviewErrorBody
```

**Async**

```python
try:
    response = await async_client.access_preview_api.create_access_preview()
    # TODO: Handle 'response' of type CreateAccessPreviewResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAccessPreviewErrorBody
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

**OnSuccess**: <code>[CreateAccessPreviewResponse](amazon_iam_access_analyzer/models/create_access_preview_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CreateAccessPreviewErrorBody](amazon_iam_access_analyzer/errors/create_access_preview_error.py)&#93;</code>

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
<summary><code>def get_access_preview(access_preview_id: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAccessPreviewResponse</code></summary>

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
try:
    response = client.access_preview_api.get_access_preview("some example string", "some example string")
    # TODO: Handle 'response' of type GetAccessPreviewResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPreviewErrorBody
```

**Async**

```python
try:
    response = await async_client.access_preview_api.get_access_preview("some example string", "some example string")
    # TODO: Handle 'response' of type GetAccessPreviewResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPreviewErrorBody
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

**OnSuccess**: <code>[GetAccessPreviewResponse](amazon_iam_access_analyzer/models/get_access_preview_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetAccessPreviewErrorBody](amazon_iam_access_analyzer/errors/get_access_preview_error.py)&#93;</code>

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
<summary><code>def list_access_preview_findings(access_preview_id: str, *, body: AccessPreviewRequestListAccessPreviewFindings | AccessPreviewRequestListAccessPreviewFindingsDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAccessPreviewFindingsResponse</code></summary>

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
try:
    response = client.access_preview_api.list_access_preview_findings("some example string")
    # TODO: Handle 'response' of type ListAccessPreviewFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccessPreviewFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.access_preview_api.list_access_preview_findings("some example string")
    # TODO: Handle 'response' of type ListAccessPreviewFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccessPreviewFindingsErrorBody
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

**OnSuccess**: <code>[ListAccessPreviewFindingsResponse](amazon_iam_access_analyzer/models/list_access_preview_findings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListAccessPreviewFindingsErrorBody](amazon_iam_access_analyzer/errors/list_access_preview_findings_error.py)&#93;</code>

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
<summary><code>def list_access_previews(analyzer_arn: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAccessPreviewsResponse</code></summary>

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
try:
    response = client.access_preview_api.list_access_previews("some example string")
    # TODO: Handle 'response' of type ListAccessPreviewsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccessPreviewsErrorBody
```

**Async**

```python
try:
    response = await async_client.access_preview_api.list_access_previews("some example string")
    # TODO: Handle 'response' of type ListAccessPreviewsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccessPreviewsErrorBody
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

**OnSuccess**: <code>[ListAccessPreviewsResponse](amazon_iam_access_analyzer/models/list_access_previews_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListAccessPreviewsErrorBody](amazon_iam_access_analyzer/errors/list_access_previews_error.py)&#93;</code>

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
<summary><code>def get_analyzed_resource(analyzer_arn: str, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAnalyzedResourceResponse</code></summary>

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
try:
    response = client.analyzed_resource_api.get_analyzed_resource("some example string", "some example string")
    # TODO: Handle 'response' of type GetAnalyzedResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalyzedResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzed_resource_api.get_analyzed_resource(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetAnalyzedResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalyzedResourceErrorBody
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

**OnSuccess**: <code>[GetAnalyzedResourceResponse](amazon_iam_access_analyzer/models/get_analyzed_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetAnalyzedResourceErrorBody](amazon_iam_access_analyzer/errors/get_analyzed_resource_error.py)&#93;</code>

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
<summary><code>def list_analyzed_resources(*, body: AnalyzedResourceRequest | AnalyzedResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAnalyzedResourcesResponse</code></summary>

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
try:
    response = client.analyzed_resource_api.list_analyzed_resources()
    # TODO: Handle 'response' of type ListAnalyzedResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalyzedResourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzed_resource_api.list_analyzed_resources()
    # TODO: Handle 'response' of type ListAnalyzedResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalyzedResourcesErrorBody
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

**OnSuccess**: <code>[ListAnalyzedResourcesResponse](amazon_iam_access_analyzer/models/list_analyzed_resources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListAnalyzedResourcesErrorBody](amazon_iam_access_analyzer/errors/list_analyzed_resources_error.py)&#93;</code>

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
<summary><code>def create_analyzer(*, body: AnalyzerRequest | AnalyzerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAnalyzerResponse</code></summary>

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
try:
    response = client.analyzer.create_analyzer()
    # TODO: Handle 'response' of type CreateAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnalyzerErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.create_analyzer()
    # TODO: Handle 'response' of type CreateAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnalyzerErrorBody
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

**OnSuccess**: <code>[CreateAnalyzerResponse](amazon_iam_access_analyzer/models/create_analyzer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CreateAnalyzerErrorBody](amazon_iam_access_analyzer/errors/create_analyzer_error.py)&#93;</code>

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
<summary><code>def create_archive_rule(analyzer_name: str, *, body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.analyzer.create_archive_rule("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateArchiveRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.create_archive_rule("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateArchiveRuleErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CreateArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/create_archive_rule_error.py)&#93;</code>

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
<summary><code>def delete_analyzer(analyzer_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.analyzer.delete_analyzer("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnalyzerErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.delete_analyzer("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnalyzerErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[DeleteAnalyzerErrorBody](amazon_iam_access_analyzer/errors/delete_analyzer_error.py)&#93;</code>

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
<summary><code>def delete_archive_rule(analyzer_name: str, rule_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.analyzer.delete_archive_rule("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteArchiveRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.delete_archive_rule("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteArchiveRuleErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[DeleteArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/delete_archive_rule_error.py)&#93;</code>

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
<summary><code>def get_analyzer(analyzer_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAnalyzerResponse</code></summary>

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
try:
    response = client.analyzer.get_analyzer("some example string")
    # TODO: Handle 'response' of type GetAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalyzerErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.get_analyzer("some example string")
    # TODO: Handle 'response' of type GetAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalyzerErrorBody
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

**OnSuccess**: <code>[GetAnalyzerResponse](amazon_iam_access_analyzer/models/get_analyzer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetAnalyzerErrorBody](amazon_iam_access_analyzer/errors/get_analyzer_error.py)&#93;</code>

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
<summary><code>def get_archive_rule(analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetArchiveRuleResponse</code></summary>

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
try:
    response = client.analyzer.get_archive_rule("some example string", "some example string")
    # TODO: Handle 'response' of type GetArchiveRuleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetArchiveRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.get_archive_rule("some example string", "some example string")
    # TODO: Handle 'response' of type GetArchiveRuleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetArchiveRuleErrorBody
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

**OnSuccess**: <code>[GetArchiveRuleResponse](amazon_iam_access_analyzer/models/get_archive_rule_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/get_archive_rule_error.py)&#93;</code>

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
<summary><code>def get_findings_statistics(*, body: AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFindingsStatisticsResponse</code></summary>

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
try:
    response = client.analyzer.get_findings_statistics()
    # TODO: Handle 'response' of type GetFindingsStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.get_findings_statistics()
    # TODO: Handle 'response' of type GetFindingsStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsStatisticsErrorBody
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

**OnSuccess**: <code>[GetFindingsStatisticsResponse](amazon_iam_access_analyzer/models/get_findings_statistics_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetFindingsStatisticsErrorBody](amazon_iam_access_analyzer/errors/get_findings_statistics_error.py)&#93;</code>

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
<summary><code>def list_analyzers(*, next_token: str | None = None, max_results: int | None = None, type_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAnalyzersResponse</code></summary>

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
try:
    response = client.analyzer.list_analyzers()
    # TODO: Handle 'response' of type ListAnalyzersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalyzersErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.list_analyzers()
    # TODO: Handle 'response' of type ListAnalyzersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalyzersErrorBody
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

**OnSuccess**: <code>[ListAnalyzersResponse](amazon_iam_access_analyzer/models/list_analyzers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListAnalyzersErrorBody](amazon_iam_access_analyzer/errors/list_analyzers_error.py)&#93;</code>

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
<summary><code>def list_archive_rules(analyzer_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListArchiveRulesResponse</code></summary>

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
try:
    response = client.analyzer.list_archive_rules("some example string")
    # TODO: Handle 'response' of type ListArchiveRulesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArchiveRulesErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.list_archive_rules("some example string")
    # TODO: Handle 'response' of type ListArchiveRulesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArchiveRulesErrorBody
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

**OnSuccess**: <code>[ListArchiveRulesResponse](amazon_iam_access_analyzer/models/list_archive_rules_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListArchiveRulesErrorBody](amazon_iam_access_analyzer/errors/list_archive_rules_error.py)&#93;</code>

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
<summary><code>def update_analyzer(analyzer_name: str, *, body: UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAnalyzerResponse</code></summary>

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
try:
    response = client.analyzer.update_analyzer("some example string")
    # TODO: Handle 'response' of type UpdateAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnalyzerErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.update_analyzer("some example string")
    # TODO: Handle 'response' of type UpdateAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnalyzerErrorBody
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

**OnSuccess**: <code>[UpdateAnalyzerResponse](amazon_iam_access_analyzer/models/update_analyzer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[UpdateAnalyzerErrorBody](amazon_iam_access_analyzer/errors/update_analyzer_error.py)&#93;</code>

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
<summary><code>def update_archive_rule(analyzer_name: str, rule_name: str, *, body: AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.analyzer.update_archive_rule("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateArchiveRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analyzer.update_archive_rule("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateArchiveRuleErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[UpdateArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/update_archive_rule_error.py)&#93;</code>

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
<summary><code>def apply_archive_rule(*, body: ArchiveRuleRequest | ArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.archive_rule.apply_archive_rule()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ApplyArchiveRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.archive_rule.apply_archive_rule()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ApplyArchiveRuleErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ApplyArchiveRuleErrorBody](amazon_iam_access_analyzer/errors/apply_archive_rule_error.py)&#93;</code>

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
<summary><code>def create_archive_rule2(analyzer_name: str, *, body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.archive_rule.create_archive_rule2("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateArchiveRule2ErrorBody
```

**Async**

```python
try:
    response = await async_client.archive_rule.create_archive_rule2("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateArchiveRule2ErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CreateArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/create_archive_rule2_error.py)&#93;</code>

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
<summary><code>def delete_archive_rule2(analyzer_name: str, rule_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.archive_rule.delete_archive_rule2("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteArchiveRule2ErrorBody
```

**Async**

```python
try:
    response = await async_client.archive_rule.delete_archive_rule2("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteArchiveRule2ErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[DeleteArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/delete_archive_rule2_error.py)&#93;</code>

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
<summary><code>def get_archive_rule2(analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetArchiveRuleResponse</code></summary>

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
try:
    response = client.archive_rule.get_archive_rule2("some example string", "some example string")
    # TODO: Handle 'response' of type GetArchiveRuleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetArchiveRule2ErrorBody
```

**Async**

```python
try:
    response = await async_client.archive_rule.get_archive_rule2("some example string", "some example string")
    # TODO: Handle 'response' of type GetArchiveRuleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetArchiveRule2ErrorBody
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

**OnSuccess**: <code>[GetArchiveRuleResponse](amazon_iam_access_analyzer/models/get_archive_rule_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/get_archive_rule2_error.py)&#93;</code>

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
<summary><code>def list_archive_rules2(analyzer_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListArchiveRulesResponse</code></summary>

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
try:
    response = client.archive_rule.list_archive_rules2("some example string")
    # TODO: Handle 'response' of type ListArchiveRulesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArchiveRules2ErrorBody
```

**Async**

```python
try:
    response = await async_client.archive_rule.list_archive_rules2("some example string")
    # TODO: Handle 'response' of type ListArchiveRulesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArchiveRules2ErrorBody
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

**OnSuccess**: <code>[ListArchiveRulesResponse](amazon_iam_access_analyzer/models/list_archive_rules_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListArchiveRules2ErrorBody](amazon_iam_access_analyzer/errors/list_archive_rules2_error.py)&#93;</code>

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
<summary><code>def update_archive_rule2(analyzer_name: str, rule_name: str, *, body: AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.archive_rule.update_archive_rule2("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateArchiveRule2ErrorBody
```

**Async**

```python
try:
    response = await async_client.archive_rule.update_archive_rule2("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateArchiveRule2ErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[UpdateArchiveRule2ErrorBody](amazon_iam_access_analyzer/errors/update_archive_rule2_error.py)&#93;</code>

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
<summary><code>def get_finding(id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetFindingResponse</code></summary>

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
try:
    response = client.finding_api.get_finding("some example string", "some example string")
    # TODO: Handle 'response' of type GetFindingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingErrorBody
```

**Async**

```python
try:
    response = await async_client.finding_api.get_finding("some example string", "some example string")
    # TODO: Handle 'response' of type GetFindingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingErrorBody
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

**OnSuccess**: <code>[GetFindingResponse](amazon_iam_access_analyzer/models/get_finding_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetFindingErrorBody](amazon_iam_access_analyzer/errors/get_finding_error.py)&#93;</code>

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
<summary><code>def list_findings(*, body: FindingRequest | FindingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFindingsResponse</code></summary>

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
try:
    response = client.finding_api.list_findings()
    # TODO: Handle 'response' of type ListFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.finding_api.list_findings()
    # TODO: Handle 'response' of type ListFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsErrorBody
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

**OnSuccess**: <code>[ListFindingsResponse](amazon_iam_access_analyzer/models/list_findings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListFindingsErrorBody](amazon_iam_access_analyzer/errors/list_findings_error.py)&#93;</code>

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
<summary><code>def update_findings(*, body: FindingRequestUpdateFindings | FindingRequestUpdateFindingsDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.finding_api.update_findings()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.finding_api.update_findings()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFindingsErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[UpdateFindingsErrorBody](amazon_iam_access_analyzer/errors/update_findings_error.py)&#93;</code>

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
<summary><code>def create_service_linked_analyzer(*, body: ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateServiceLinkedAnalyzerResponse</code></summary>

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
try:
    response = client.operations.create_service_linked_analyzer()
    # TODO: Handle 'response' of type CreateServiceLinkedAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateServiceLinkedAnalyzerErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_service_linked_analyzer()
    # TODO: Handle 'response' of type CreateServiceLinkedAnalyzerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateServiceLinkedAnalyzerErrorBody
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

**OnSuccess**: <code>[CreateServiceLinkedAnalyzerResponse](amazon_iam_access_analyzer/models/create_service_linked_analyzer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CreateServiceLinkedAnalyzerErrorBody](amazon_iam_access_analyzer/errors/create_service_linked_analyzer_error.py)&#93;</code>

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
<summary><code>def delete_service_linked_analyzer(analyzer_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.operations.delete_service_linked_analyzer("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteServiceLinkedAnalyzerErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_service_linked_analyzer("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteServiceLinkedAnalyzerErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[DeleteServiceLinkedAnalyzerErrorBody](amazon_iam_access_analyzer/errors/delete_service_linked_analyzer_error.py)&#93;</code>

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
<summary><code>def generate_finding_recommendation(id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.operations.generate_finding_recommendation("some example string", "some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateFindingRecommendationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.generate_finding_recommendation(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateFindingRecommendationErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GenerateFindingRecommendationErrorBody](amazon_iam_access_analyzer/errors/generate_finding_recommendation_error.py)&#93;</code>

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
<summary><code>def get_finding_recommendation(id_: str, analyzer_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFindingRecommendationResponse</code></summary>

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
try:
    response = client.operations.get_finding_recommendation("some example string", "some example string")
    # TODO: Handle 'response' of type GetFindingRecommendationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingRecommendationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_finding_recommendation("some example string", "some example string")
    # TODO: Handle 'response' of type GetFindingRecommendationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingRecommendationErrorBody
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

**OnSuccess**: <code>[GetFindingRecommendationResponse](amazon_iam_access_analyzer/models/get_finding_recommendation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetFindingRecommendationErrorBody](amazon_iam_access_analyzer/errors/get_finding_recommendation_error.py)&#93;</code>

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
<summary><code>def get_finding_v2(id_: str, analyzer_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFindingV2Response</code></summary>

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
try:
    response = client.operations.get_finding_v2("some example string", "some example string")
    # TODO: Handle 'response' of type GetFindingV2Response
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_finding_v2("some example string", "some example string")
    # TODO: Handle 'response' of type GetFindingV2Response
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingV2ErrorBody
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

**OnSuccess**: <code>[GetFindingV2Response](amazon_iam_access_analyzer/models/get_finding_v2_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetFindingV2ErrorBody](amazon_iam_access_analyzer/errors/get_finding_v2_error.py)&#93;</code>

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
<summary><code>def list_findings_v2(*, body: Findingv2Request | Findingv2RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFindingsV2Response</code></summary>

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
try:
    response = client.operations.list_findings_v2()
    # TODO: Handle 'response' of type ListFindingsV2Response
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_findings_v2()
    # TODO: Handle 'response' of type ListFindingsV2Response
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsV2ErrorBody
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

**OnSuccess**: <code>[ListFindingsV2Response](amazon_iam_access_analyzer/models/list_findings_v2_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListFindingsV2ErrorBody](amazon_iam_access_analyzer/errors/list_findings_v2_error.py)&#93;</code>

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
<summary><code>def cancel_policy_generation(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.policy.cancel_policy_generation("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelPolicyGenerationErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.cancel_policy_generation("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelPolicyGenerationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CancelPolicyGenerationErrorBody](amazon_iam_access_analyzer/errors/cancel_policy_generation_error.py)&#93;</code>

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
<summary><code>def check_access_not_granted(*, body: PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CheckAccessNotGrantedResponse</code></summary>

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
try:
    response = client.policy.check_access_not_granted(
        body=PolicyCheckAccessNotGrantedRequest(
            policy_document="{\"Version\":\"2012-10-17\",\"Id\":\"123\",\"Statement\":[{\"Sid\":\"AllowJohnDoe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:user/JohnDoe\"},\"Action\":\"s3:GetObject\",\"Resource\":\"*\"}]}",
            access=[Access(actions=["s3:PutObject"])],
            policy_type="RESOURCE_POLICY",
        ),
    )
    # TODO: Handle 'response' of type CheckAccessNotGrantedResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckAccessNotGrantedErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.check_access_not_granted(
        body=PolicyCheckAccessNotGrantedRequest(
            policy_document="{\"Version\":\"2012-10-17\",\"Id\":\"123\",\"Statement\":[{\"Sid\":\"AllowJohnDoe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:user/JohnDoe\"},\"Action\":\"s3:GetObject\",\"Resource\":\"*\"}]}",
            access=[Access(actions=["s3:PutObject"])],
            policy_type="RESOURCE_POLICY",
        ),
    )
    # TODO: Handle 'response' of type CheckAccessNotGrantedResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckAccessNotGrantedErrorBody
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

**OnSuccess**: <code>[CheckAccessNotGrantedResponse](amazon_iam_access_analyzer/models/check_access_not_granted_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CheckAccessNotGrantedErrorBody](amazon_iam_access_analyzer/errors/check_access_not_granted_error.py)&#93;</code>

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
<summary><code>def check_no_new_access(*, body: PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CheckNoNewAccessResponse</code></summary>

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
try:
    response = client.policy.check_no_new_access()
    # TODO: Handle 'response' of type CheckNoNewAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckNoNewAccessErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.check_no_new_access()
    # TODO: Handle 'response' of type CheckNoNewAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckNoNewAccessErrorBody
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

**OnSuccess**: <code>[CheckNoNewAccessResponse](amazon_iam_access_analyzer/models/check_no_new_access_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CheckNoNewAccessErrorBody](amazon_iam_access_analyzer/errors/check_no_new_access_error.py)&#93;</code>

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
<summary><code>def check_no_public_access(*, body: PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CheckNoPublicAccessResponse</code></summary>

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
try:
    response = client.policy.check_no_public_access(
        body=PolicyCheckNoPublicAccessRequest(
            policy_document="{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Bob\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::111122223333:user/JohnDoe\"},\"Action\":[\"s3:GetObject\"]}]}",
            resource_type="AWS::S3::Bucket",
        ),
    )
    # TODO: Handle 'response' of type CheckNoPublicAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckNoPublicAccessErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.check_no_public_access(
        body=PolicyCheckNoPublicAccessRequest(
            policy_document="{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Bob\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::111122223333:user/JohnDoe\"},\"Action\":[\"s3:GetObject\"]}]}",
            resource_type="AWS::S3::Bucket",
        ),
    )
    # TODO: Handle 'response' of type CheckNoPublicAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckNoPublicAccessErrorBody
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

**OnSuccess**: <code>[CheckNoPublicAccessResponse](amazon_iam_access_analyzer/models/check_no_public_access_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[CheckNoPublicAccessErrorBody](amazon_iam_access_analyzer/errors/check_no_public_access_error.py)&#93;</code>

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
<summary><code>def get_generated_policy(job_id: str, *, include_resource_placeholders: bool | None = None, include_service_level_template: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> GetGeneratedPolicyResponse</code></summary>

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
try:
    response = client.policy.get_generated_policy("some example string")
    # TODO: Handle 'response' of type GetGeneratedPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGeneratedPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.get_generated_policy("some example string")
    # TODO: Handle 'response' of type GetGeneratedPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGeneratedPolicyErrorBody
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

**OnSuccess**: <code>[GetGeneratedPolicyResponse](amazon_iam_access_analyzer/models/get_generated_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[GetGeneratedPolicyErrorBody](amazon_iam_access_analyzer/errors/get_generated_policy_error.py)&#93;</code>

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
<summary><code>def list_policy_generations(*, principal_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPolicyGenerationsResponse</code></summary>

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
try:
    response = client.policy.list_policy_generations()
    # TODO: Handle 'response' of type ListPolicyGenerationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPolicyGenerationsErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.list_policy_generations()
    # TODO: Handle 'response' of type ListPolicyGenerationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPolicyGenerationsErrorBody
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

**OnSuccess**: <code>[ListPolicyGenerationsResponse](amazon_iam_access_analyzer/models/list_policy_generations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListPolicyGenerationsErrorBody](amazon_iam_access_analyzer/errors/list_policy_generations_error.py)&#93;</code>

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
<summary><code>def start_policy_generation(*, body: PolicyGenerationRequest | PolicyGenerationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartPolicyGenerationResponse</code></summary>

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
try:
    response = client.policy.start_policy_generation()
    # TODO: Handle 'response' of type StartPolicyGenerationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPolicyGenerationErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.start_policy_generation()
    # TODO: Handle 'response' of type StartPolicyGenerationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPolicyGenerationErrorBody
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

**OnSuccess**: <code>[StartPolicyGenerationResponse](amazon_iam_access_analyzer/models/start_policy_generation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[StartPolicyGenerationErrorBody](amazon_iam_access_analyzer/errors/start_policy_generation_error.py)&#93;</code>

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
<summary><code>def validate_policy(*, max_results: int | None = None, next_token: str | None = None, body: PolicyValidationRequest | PolicyValidationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ValidatePolicyResponse</code></summary>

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
try:
    response = client.policy.validate_policy()
    # TODO: Handle 'response' of type ValidatePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidatePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.validate_policy()
    # TODO: Handle 'response' of type ValidatePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidatePolicyErrorBody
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

**OnSuccess**: <code>[ValidatePolicyResponse](amazon_iam_access_analyzer/models/validate_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ValidatePolicyErrorBody](amazon_iam_access_analyzer/errors/validate_policy_error.py)&#93;</code>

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
<summary><code>def start_resource_scan(*, body: ResourceScanRequest | ResourceScanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.resource.start_resource_scan()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartResourceScanErrorBody
```

**Async**

```python
try:
    response = await async_client.resource.start_resource_scan()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartResourceScanErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[StartResourceScanErrorBody](amazon_iam_access_analyzer/errors/start_resource_scan_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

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
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_iam_access_analyzer/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_iam_access_analyzer/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_iam_access_analyzer/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_access_analyzer/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_iam_access_analyzer/errors/untag_resource_error.py)&#93;</code>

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

