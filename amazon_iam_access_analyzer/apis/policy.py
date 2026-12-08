from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_policy_generation_error import (
    CancelPolicyGenerationErrorBody,
    cancel_policy_generation_error_mapper,
)
from ..errors.check_access_not_granted_error import (
    CheckAccessNotGrantedErrorBody,
    check_access_not_granted_error_mapper,
)
from ..errors.check_no_new_access_error import CheckNoNewAccessErrorBody, check_no_new_access_error_mapper
from ..errors.check_no_public_access_error import CheckNoPublicAccessErrorBody, check_no_public_access_error_mapper
from ..errors.get_generated_policy_error import GetGeneratedPolicyErrorBody, get_generated_policy_error_mapper
from ..errors.list_policy_generations_error import ListPolicyGenerationsErrorBody, list_policy_generations_error_mapper
from ..errors.start_policy_generation_error import StartPolicyGenerationErrorBody, start_policy_generation_error_mapper
from ..errors.validate_policy_error import ValidatePolicyErrorBody, validate_policy_error_mapper
from ..models.check_access_not_granted_response import CheckAccessNotGrantedResponse
from ..models.check_no_new_access_response import CheckNoNewAccessResponse
from ..models.check_no_public_access_response import CheckNoPublicAccessResponse
from ..models.get_generated_policy_response import GetGeneratedPolicyResponse
from ..models.list_policy_generations_response import ListPolicyGenerationsResponse
from ..models.policy_check_access_not_granted_request import (
    PolicyCheckAccessNotGrantedRequest,
    PolicyCheckAccessNotGrantedRequestDict,
)
from ..models.policy_check_no_new_access_request import PolicyCheckNoNewAccessRequest, PolicyCheckNoNewAccessRequestDict
from ..models.policy_check_no_public_access_request import (
    PolicyCheckNoPublicAccessRequest,
    PolicyCheckNoPublicAccessRequestDict,
)
from ..models.policy_generation_request import PolicyGenerationRequest, PolicyGenerationRequestDict
from ..models.policy_validation_request import PolicyValidationRequest, PolicyValidationRequestDict
from ..models.start_policy_generation_response import StartPolicyGenerationResponse
from ..models.validate_policy_response import ValidatePolicyResponse
from ..server.server import Server


class Policy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyWithRawResponse(client, server, auth)

    def cancel_policy_generation(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels the requested policy generation.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.cancel_policy_generation(job_id, request_options=request_options))

    def check_access_not_granted(
        self,
        *,
        body: PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CheckAccessNotGrantedResponse:
        """Checks whether the specified access isn't allowed by a policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; ValidationException
                ThrottlingException UnprocessableEntityException ``error`` is ``InvalidParameterException |
                AccessDeniedException | UnprocessableEntityException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.check_access_not_granted(body=body, request_options=request_options))

    def check_no_new_access(
        self,
        *,
        body: PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CheckNoNewAccessResponse:
        """Checks whether new access is allowed for an updated policy when compared to the existing policy. You can find
        examples for reference policies and learn how to set up and run a custom policy check for new access in the IAM
        Access Analyzer custom policy checks samples repository on GitHub. The reference policies in this repository are
        meant to be passed to the existingPolicyDocument request parameter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; ValidationException
                ThrottlingException UnprocessableEntityException ``error`` is ``InvalidParameterException |
                AccessDeniedException | UnprocessableEntityException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.check_no_new_access(body=body, request_options=request_options))

    def check_no_public_access(
        self,
        *,
        body: PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CheckNoPublicAccessResponse:
        """Checks whether a resource policy can grant public access to the specified resource type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; ValidationException
                ThrottlingException UnprocessableEntityException ``error`` is ``InvalidParameterException |
                AccessDeniedException | UnprocessableEntityException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.check_no_public_access(body=body, request_options=request_options))

    def get_generated_policy(
        self,
        job_id: str,
        *,
        include_resource_placeholders: bool | None = None,
        include_service_level_template: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetGeneratedPolicyResponse:
        """Retrieves the policy that was generated using StartPolicyGeneration.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            include_resource_placeholders: The level of detail that you want to generate. You can specify whether to
                generate policies with placeholders for resource ARNs for actions that support resource level
                granularity in policies. For example, in the resource section of a policy, you can receive a placeholder
                such as "Resource":"arn:aws:s3:::${BucketName}" instead of "*".
            include_service_level_template: The level of detail that you want to generate. You can specify whether to
                generate service-level policies. IAM Access Analyzer uses iam:servicelastaccessed to identify services
                that have been used recently to create this service-level template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_generated_policy(
                job_id,
                include_resource_placeholders=include_resource_placeholders,
                include_service_level_template=include_service_level_template,
                request_options=request_options,
            ),
        )

    def list_policy_generations(
        self,
        *,
        principal_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationsResponse:
        """Lists all of the policy generations requested in the last seven days.

        Args:
            principal_arn: The ARN of the IAM entity (user or role) for which you are generating a policy. Use this with
                ListGeneratedPolicies to filter the results to only include results for a specific principal.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_generations(
                principal_arn=principal_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def start_policy_generation(
        self,
        *,
        body: PolicyGenerationRequest | PolicyGenerationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartPolicyGenerationResponse:
        """Starts the policy generation request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_policy_generation(body=body, request_options=request_options))

    def validate_policy(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: PolicyValidationRequest | PolicyValidationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ValidatePolicyResponse:
        """Requests the validation of a policy and returns a list of findings. The findings help you identify issues and
        provide actionable recommendations to resolve the issue and enable you to author functional policies that meet
        security best practices.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.validate_policy(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PolicyWithRawResponse:
        return self._with_raw_response


class AsyncPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyWithRawResponse(client, server, auth)

    async def cancel_policy_generation(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels the requested policy generation.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.cancel_policy_generation(job_id, request_options=request_options))

    async def check_access_not_granted(
        self,
        *,
        body: PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CheckAccessNotGrantedResponse:
        """Checks whether the specified access isn't allowed by a policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; ValidationException
                ThrottlingException UnprocessableEntityException ``error`` is ``InvalidParameterException |
                AccessDeniedException | UnprocessableEntityException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.check_access_not_granted(body=body, request_options=request_options)
        )

    async def check_no_new_access(
        self,
        *,
        body: PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CheckNoNewAccessResponse:
        """Checks whether new access is allowed for an updated policy when compared to the existing policy. You can find
        examples for reference policies and learn how to set up and run a custom policy check for new access in the IAM
        Access Analyzer custom policy checks samples repository on GitHub. The reference policies in this repository are
        meant to be passed to the existingPolicyDocument request parameter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; ValidationException
                ThrottlingException UnprocessableEntityException ``error`` is ``InvalidParameterException |
                AccessDeniedException | UnprocessableEntityException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.check_no_new_access(body=body, request_options=request_options))

    async def check_no_public_access(
        self,
        *,
        body: PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CheckNoPublicAccessResponse:
        """Checks whether a resource policy can grant public access to the specified resource type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; ValidationException
                ThrottlingException UnprocessableEntityException ``error`` is ``InvalidParameterException |
                AccessDeniedException | UnprocessableEntityException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.check_no_public_access(body=body, request_options=request_options))

    async def get_generated_policy(
        self,
        job_id: str,
        *,
        include_resource_placeholders: bool | None = None,
        include_service_level_template: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetGeneratedPolicyResponse:
        """Retrieves the policy that was generated using StartPolicyGeneration.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            include_resource_placeholders: The level of detail that you want to generate. You can specify whether to
                generate policies with placeholders for resource ARNs for actions that support resource level
                granularity in policies. For example, in the resource section of a policy, you can receive a placeholder
                such as "Resource":"arn:aws:s3:::${BucketName}" instead of "*".
            include_service_level_template: The level of detail that you want to generate. You can specify whether to
                generate service-level policies. IAM Access Analyzer uses iam:servicelastaccessed to identify services
                that have been used recently to create this service-level template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_generated_policy(
                job_id,
                include_resource_placeholders=include_resource_placeholders,
                include_service_level_template=include_service_level_template,
                request_options=request_options,
            ),
        )

    async def list_policy_generations(
        self,
        *,
        principal_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationsResponse:
        """Lists all of the policy generations requested in the last seven days.

        Args:
            principal_arn: The ARN of the IAM entity (user or role) for which you are generating a policy. Use this with
                ListGeneratedPolicies to filter the results to only include results for a specific principal.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_generations(
                principal_arn=principal_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def start_policy_generation(
        self,
        *,
        body: PolicyGenerationRequest | PolicyGenerationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartPolicyGenerationResponse:
        """Starts the policy generation request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_policy_generation(body=body, request_options=request_options))

    async def validate_policy(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: PolicyValidationRequest | PolicyValidationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ValidatePolicyResponse:
        """Requests the validation of a policy and returns a list of findings. The findings help you identify issues and
        provide actionable recommendations to resolve the issue and enable you to author functional policies that meet
        security best practices.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.validate_policy(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPolicyWithRawResponse:
        return self._with_raw_response


class PolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_policy_generation(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelPolicyGenerationErrorBody]:
        """Cancels the requested policy generation.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/policy/generation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_policy_generation_error_mapper,
            request_options=request_options,
        )

    def check_access_not_granted(
        self,
        *,
        body: PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckAccessNotGrantedResponse, CheckAccessNotGrantedErrorBody]:
        """Checks whether the specified access isn't allowed by a policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/check-access-not-granted"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CheckAccessNotGrantedResponse],
            error_mapper=check_access_not_granted_error_mapper,
            request_options=request_options,
        )

    def check_no_new_access(
        self,
        *,
        body: PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckNoNewAccessResponse, CheckNoNewAccessErrorBody]:
        """Checks whether new access is allowed for an updated policy when compared to the existing policy. You can find
        examples for reference policies and learn how to set up and run a custom policy check for new access in the IAM
        Access Analyzer custom policy checks samples repository on GitHub. The reference policies in this repository are
        meant to be passed to the existingPolicyDocument request parameter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/check-no-new-access"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CheckNoNewAccessResponse],
            error_mapper=check_no_new_access_error_mapper,
            request_options=request_options,
        )

    def check_no_public_access(
        self,
        *,
        body: PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckNoPublicAccessResponse, CheckNoPublicAccessErrorBody]:
        """Checks whether a resource policy can grant public access to the specified resource type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/check-no-public-access"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CheckNoPublicAccessResponse],
            error_mapper=check_no_public_access_error_mapper,
            request_options=request_options,
        )

    def get_generated_policy(
        self,
        job_id: str,
        *,
        include_resource_placeholders: bool | None = None,
        include_service_level_template: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetGeneratedPolicyResponse, GetGeneratedPolicyErrorBody]:
        """Retrieves the policy that was generated using StartPolicyGeneration.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            include_resource_placeholders: The level of detail that you want to generate. You can specify whether to
                generate policies with placeholders for resource ARNs for actions that support resource level
                granularity in policies. For example, in the resource section of a policy, you can receive a placeholder
                such as "Resource":"arn:aws:s3:::${BucketName}" instead of "*".
            include_service_level_template: The level of detail that you want to generate. You can specify whether to
                generate service-level policies. IAM Access Analyzer uses iam:servicelastaccessed to identify services
                that have been used recently to create this service-level template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policy/generation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[bool | None]("includeResourcePlaceholders", include_resource_placeholders),
                param[bool | None]("includeServiceLevelTemplate", include_service_level_template),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGeneratedPolicyResponse],
            error_mapper=get_generated_policy_error_mapper,
            request_options=request_options,
        )

    def list_policy_generations(
        self,
        *,
        principal_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationsResponse, ListPolicyGenerationsErrorBody]:
        """Lists all of the policy generations requested in the last seven days.

        Args:
            principal_arn: The ARN of the IAM entity (user or role) for which you are generating a policy. Use this with
                ListGeneratedPolicies to filter the results to only include results for a specific principal.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policy/generation"),
            query_params=[
                param[str | None]("principalArn", principal_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyGenerationsResponse],
            error_mapper=list_policy_generations_error_mapper,
            request_options=request_options,
        )

    def start_policy_generation(
        self,
        *,
        body: PolicyGenerationRequest | PolicyGenerationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartPolicyGenerationResponse, StartPolicyGenerationErrorBody]:
        """Starts the policy generation request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/policy/generation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyGenerationRequest | PolicyGenerationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartPolicyGenerationResponse],
            error_mapper=start_policy_generation_error_mapper,
            request_options=request_options,
        )

    def validate_policy(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: PolicyValidationRequest | PolicyValidationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidatePolicyResponse, ValidatePolicyErrorBody]:
        """Requests the validation of a policy and returns a list of findings. The findings help you identify issues and
        provide actionable recommendations to resolve the issue and enable you to author functional policies that meet
        security best practices.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/validation"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyValidationRequest | PolicyValidationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ValidatePolicyResponse],
            error_mapper=validate_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_policy_generation(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelPolicyGenerationErrorBody]:
        """Cancels the requested policy generation.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/policy/generation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_policy_generation_error_mapper,
            request_options=request_options,
        )

    async def check_access_not_granted(
        self,
        *,
        body: PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckAccessNotGrantedResponse, CheckAccessNotGrantedErrorBody]:
        """Checks whether the specified access isn't allowed by a policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/check-access-not-granted"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyCheckAccessNotGrantedRequest | PolicyCheckAccessNotGrantedRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CheckAccessNotGrantedResponse],
            error_mapper=check_access_not_granted_error_mapper,
            request_options=request_options,
        )

    async def check_no_new_access(
        self,
        *,
        body: PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckNoNewAccessResponse, CheckNoNewAccessErrorBody]:
        """Checks whether new access is allowed for an updated policy when compared to the existing policy. You can find
        examples for reference policies and learn how to set up and run a custom policy check for new access in the IAM
        Access Analyzer custom policy checks samples repository on GitHub. The reference policies in this repository are
        meant to be passed to the existingPolicyDocument request parameter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/check-no-new-access"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyCheckNoNewAccessRequest | PolicyCheckNoNewAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CheckNoNewAccessResponse],
            error_mapper=check_no_new_access_error_mapper,
            request_options=request_options,
        )

    async def check_no_public_access(
        self,
        *,
        body: PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckNoPublicAccessResponse, CheckNoPublicAccessErrorBody]:
        """Checks whether a resource policy can grant public access to the specified resource type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/check-no-public-access"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyCheckNoPublicAccessRequest | PolicyCheckNoPublicAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CheckNoPublicAccessResponse],
            error_mapper=check_no_public_access_error_mapper,
            request_options=request_options,
        )

    async def get_generated_policy(
        self,
        job_id: str,
        *,
        include_resource_placeholders: bool | None = None,
        include_service_level_template: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetGeneratedPolicyResponse, GetGeneratedPolicyErrorBody]:
        """Retrieves the policy that was generated using StartPolicyGeneration.

        Args:
            job_id: The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with
                GetGeneratedPolicy to retrieve the generated policies or used with CancelPolicyGeneration to cancel the
                policy generation request.
            include_resource_placeholders: The level of detail that you want to generate. You can specify whether to
                generate policies with placeholders for resource ARNs for actions that support resource level
                granularity in policies. For example, in the resource section of a policy, you can receive a placeholder
                such as "Resource":"arn:aws:s3:::${BucketName}" instead of "*".
            include_service_level_template: The level of detail that you want to generate. You can specify whether to
                generate service-level policies. IAM Access Analyzer uses iam:servicelastaccessed to identify services
                that have been used recently to create this service-level template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policy/generation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[bool | None]("includeResourcePlaceholders", include_resource_placeholders),
                param[bool | None]("includeServiceLevelTemplate", include_service_level_template),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGeneratedPolicyResponse],
            error_mapper=get_generated_policy_error_mapper,
            request_options=request_options,
        )

    async def list_policy_generations(
        self,
        *,
        principal_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationsResponse, ListPolicyGenerationsErrorBody]:
        """Lists all of the policy generations requested in the last seven days.

        Args:
            principal_arn: The ARN of the IAM entity (user or role) for which you are generating a policy. Use this with
                ListGeneratedPolicies to filter the results to only include results for a specific principal.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policy/generation"),
            query_params=[
                param[str | None]("principalArn", principal_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyGenerationsResponse],
            error_mapper=list_policy_generations_error_mapper,
            request_options=request_options,
        )

    async def start_policy_generation(
        self,
        *,
        body: PolicyGenerationRequest | PolicyGenerationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartPolicyGenerationResponse, StartPolicyGenerationErrorBody]:
        """Starts the policy generation request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/policy/generation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyGenerationRequest | PolicyGenerationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartPolicyGenerationResponse],
            error_mapper=start_policy_generation_error_mapper,
            request_options=request_options,
        )

    async def validate_policy(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: PolicyValidationRequest | PolicyValidationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidatePolicyResponse, ValidatePolicyErrorBody]:
        """Requests the validation of a policy and returns a list of findings. The findings help you identify issues and
        provide actionable recommendations to resolve the issue and enable you to author functional policies that meet
        security best practices.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policy/validation"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyValidationRequest | PolicyValidationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ValidatePolicyResponse],
            error_mapper=validate_policy_error_mapper,
            request_options=request_options,
        )
