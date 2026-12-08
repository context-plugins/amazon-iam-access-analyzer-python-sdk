<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policy — operations

Accessor: `client.policy` · Source: `amazon_iam_access_analyzer/apis/policy.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy.cancel_policy_generation

- **Route**: `PUT /policy/generation/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def cancel_policy_generation(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelPolicyGenerationErrorBody]`
- **Error**: `CancelPolicyGenerationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelPolicyGenerationErrorBody` | `amazon_iam_access_analyzer/errors/cancel_policy_generation_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.policy.check_access_not_granted

- **Route**: `POST /policy/check-access-not-granted`
- **Auth**: `sigv4`
- **Signature**: `def check_access_not_granted(*, body: PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CheckAccessNotGrantedResponse`
- **Returns (raw)**: `ApiResult[CheckAccessNotGrantedResponse, CheckAccessNotGrantedErrorBody]`
- **Error**: `CheckAccessNotGrantedErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `UnprocessableEntityException` [422] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyCheckAccessNotGrantedRequest` | `amazon_iam_access_analyzer/models/policy_check_access_not_granted_request.py` |
| `PolicyCheckAccessNotGrantedRequestDict` | `amazon_iam_access_analyzer/models/policy_check_access_not_granted_request.py` |
| `CheckAccessNotGrantedResponse` | `amazon_iam_access_analyzer/models/check_access_not_granted_response.py` |
| `CheckAccessNotGrantedErrorBody` | `amazon_iam_access_analyzer/errors/check_access_not_granted_error.py` |
| `InvalidParameterException` | `amazon_iam_access_analyzer/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `UnprocessableEntityException` | `amazon_iam_access_analyzer/models/unprocessable_entity_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.policy.check_no_new_access

- **Route**: `POST /policy/check-no-new-access`
- **Auth**: `sigv4`
- **Signature**: `def check_no_new_access(*, body: PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CheckNoNewAccessResponse`
- **Returns (raw)**: `ApiResult[CheckNoNewAccessResponse, CheckNoNewAccessErrorBody]`
- **Error**: `CheckNoNewAccessErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `UnprocessableEntityException` [422] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyCheckNoNewAccessRequest` | `amazon_iam_access_analyzer/models/policy_check_no_new_access_request.py` |
| `PolicyCheckNoNewAccessRequestDict` | `amazon_iam_access_analyzer/models/policy_check_no_new_access_request.py` |
| `CheckNoNewAccessResponse` | `amazon_iam_access_analyzer/models/check_no_new_access_response.py` |
| `CheckNoNewAccessErrorBody` | `amazon_iam_access_analyzer/errors/check_no_new_access_error.py` |
| `InvalidParameterException` | `amazon_iam_access_analyzer/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `UnprocessableEntityException` | `amazon_iam_access_analyzer/models/unprocessable_entity_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.policy.check_no_public_access

- **Route**: `POST /policy/check-no-public-access`
- **Auth**: `sigv4`
- **Signature**: `def check_no_public_access(*, body: PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CheckNoPublicAccessResponse`
- **Returns (raw)**: `ApiResult[CheckNoPublicAccessResponse, CheckNoPublicAccessErrorBody]`
- **Error**: `CheckNoPublicAccessErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `UnprocessableEntityException` [422] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyCheckNoPublicAccessRequest` | `amazon_iam_access_analyzer/models/policy_check_no_public_access_request.py` |
| `PolicyCheckNoPublicAccessRequestDict` | `amazon_iam_access_analyzer/models/policy_check_no_public_access_request.py` |
| `CheckNoPublicAccessResponse` | `amazon_iam_access_analyzer/models/check_no_public_access_response.py` |
| `CheckNoPublicAccessErrorBody` | `amazon_iam_access_analyzer/errors/check_no_public_access_error.py` |
| `InvalidParameterException` | `amazon_iam_access_analyzer/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `UnprocessableEntityException` | `amazon_iam_access_analyzer/models/unprocessable_entity_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.policy.get_generated_policy

- **Route**: `GET /policy/generation/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_generated_policy(job_id: str, *, include_resource_placeholders: bool | None = None, include_service_level_template: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `include_resource_placeholders` — query `includeResourcePlaceholders` · `include_service_level_template` — query `includeServiceLevelTemplate`
- **Returns (parsed)**: `GetGeneratedPolicyResponse`
- **Returns (raw)**: `ApiResult[GetGeneratedPolicyResponse, GetGeneratedPolicyErrorBody]`
- **Error**: `GetGeneratedPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGeneratedPolicyResponse` | `amazon_iam_access_analyzer/models/get_generated_policy_response.py` |
| `GetGeneratedPolicyErrorBody` | `amazon_iam_access_analyzer/errors/get_generated_policy_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.policy.list_policy_generations

- **Route**: `GET /policy/generation`
- **Auth**: `sigv4`
- **Signature**: `def list_policy_generations(*, principal_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `principal_arn` — query `principalArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPolicyGenerationsResponse`
- **Returns (raw)**: `ApiResult[ListPolicyGenerationsResponse, ListPolicyGenerationsErrorBody]`
- **Error**: `ListPolicyGenerationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyGenerationsResponse` | `amazon_iam_access_analyzer/models/list_policy_generations_response.py` |
| `ListPolicyGenerationsErrorBody` | `amazon_iam_access_analyzer/errors/list_policy_generations_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.policy.start_policy_generation

- **Route**: `PUT /policy/generation`
- **Auth**: `sigv4`
- **Signature**: `def start_policy_generation(*, body: PolicyGenerationRequest | PolicyGenerationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartPolicyGenerationResponse`
- **Returns (raw)**: `ApiResult[StartPolicyGenerationResponse, StartPolicyGenerationErrorBody]`
- **Error**: `StartPolicyGenerationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyGenerationRequest` | `amazon_iam_access_analyzer/models/policy_generation_request.py` |
| `PolicyGenerationRequestDict` | `amazon_iam_access_analyzer/models/policy_generation_request.py` |
| `StartPolicyGenerationResponse` | `amazon_iam_access_analyzer/models/start_policy_generation_response.py` |
| `StartPolicyGenerationErrorBody` | `amazon_iam_access_analyzer/errors/start_policy_generation_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iam_access_analyzer/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ConflictException` | `amazon_iam_access_analyzer/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

### client.policy.validate_policy

- **Route**: `POST /policy/validation`
- **Auth**: `sigv4`
- **Signature**: `def validate_policy(*, max_results: int | None = None, next_token: str | None = None, body: PolicyValidationRequest | PolicyValidationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ValidatePolicyResponse`
- **Returns (raw)**: `ApiResult[ValidatePolicyResponse, ValidatePolicyErrorBody]`
- **Error**: `ValidatePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyValidationRequest` | `amazon_iam_access_analyzer/models/policy_validation_request.py` |
| `PolicyValidationRequestDict` | `amazon_iam_access_analyzer/models/policy_validation_request.py` |
| `ValidatePolicyResponse` | `amazon_iam_access_analyzer/models/validate_policy_response.py` |
| `ValidatePolicyErrorBody` | `amazon_iam_access_analyzer/errors/validate_policy_error.py` |
| `ValidationException` | `amazon_iam_access_analyzer/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam_access_analyzer/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iam_access_analyzer/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iam_access_analyzer/models/internal_server_exception.py` |

