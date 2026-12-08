from __future__ import annotations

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
from ..errors.create_service_linked_analyzer_error import (
    CreateServiceLinkedAnalyzerErrorBody,
    create_service_linked_analyzer_error_mapper,
)
from ..errors.delete_service_linked_analyzer_error import (
    DeleteServiceLinkedAnalyzerErrorBody,
    delete_service_linked_analyzer_error_mapper,
)
from ..errors.generate_finding_recommendation_error import (
    GenerateFindingRecommendationErrorBody,
    generate_finding_recommendation_error_mapper,
)
from ..errors.get_finding_recommendation_error import (
    GetFindingRecommendationErrorBody,
    get_finding_recommendation_error_mapper,
)
from ..errors.get_finding_v2_error import GetFindingV2ErrorBody, get_finding_v2_error_mapper
from ..errors.list_findings_v2_error import ListFindingsV2ErrorBody, list_findings_v2_error_mapper
from ..models.create_service_linked_analyzer_response import CreateServiceLinkedAnalyzerResponse
from ..models.findingv2_request import Findingv2Request, Findingv2RequestDict
from ..models.get_finding_recommendation_response import GetFindingRecommendationResponse
from ..models.get_finding_v2_response import GetFindingV2Response
from ..models.list_findings_v2_response import ListFindingsV2Response
from ..models.service_linked_analyzer_request import ServiceLinkedAnalyzerRequest, ServiceLinkedAnalyzerRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_service_linked_analyzer(
        self,
        *,
        body: ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateServiceLinkedAnalyzerResponse:
        """Creates a service-linked analyzer managed by an Amazon Web Services service. This operation can only be
        invoked by authorized Amazon Web Services services. Direct customer invocation returns AccessDeniedException.
        Service-linked analyzers enable Amazon Web Services services to create and manage analyzers on behalf of
        customers. The lifecycle of these analyzers is managed by the calling service.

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
        return unwrap(
            self._with_raw_response.create_service_linked_analyzer(body=body, request_options=request_options)
        )

    def delete_service_linked_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a service-linked analyzer. This operation can be invoked by both authorized Amazon Web Services
        services and customers. When invoked by a customer, IAM Access Analyzer performs a callback to the managing
        service to verify whether the analyzer is still in use and can be deleted. If the service indicates the analyzer
        is still in use, the deletion is rejected with ConflictException.

        Args:
            analyzer_name: The name of the service-linked analyzer to delete. Service-linked analyzer names follow the
                format _AccessAnalyzerFor{ServiceName}-{Id}.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_service_linked_analyzer(
                analyzer_name, client_token=client_token, request_options=request_options
            ),
        )

    def generate_finding_recommendation(
        self, id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Creates a recommendation for an unused permissions finding.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.generate_finding_recommendation(id_, analyzer_arn, request_options=request_options)
        )

    def get_finding_recommendation(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingRecommendationResponse:
        """Retrieves information about a finding recommendation for the specified analyzer.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_finding_recommendation(
                id_, analyzer_arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def get_finding_v2(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingV2Response:
        """Retrieves information about the specified finding. GetFinding and GetFindingV2 both use
        access-analyzer:GetFinding in the Action element of an IAM policy statement. You must have permission to perform
        the access-analyzer:GetFinding action.

        Args:
            id_: The ID of the finding to retrieve.
            analyzer_arn: The ARN of the analyzer that generated the finding.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_finding_v2(
                id_, analyzer_arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_findings_v2(
        self,
        *,
        body: Findingv2Request | Findingv2RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingsV2Response:
        """Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use
        access-analyzer:ListFindings in the Action element of an IAM policy statement. You must have permission to
        perform the access-analyzer:ListFindings action. To learn about filter keys that you can use to retrieve a list
        of findings, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_findings_v2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_service_linked_analyzer(
        self,
        *,
        body: ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateServiceLinkedAnalyzerResponse:
        """Creates a service-linked analyzer managed by an Amazon Web Services service. This operation can only be
        invoked by authorized Amazon Web Services services. Direct customer invocation returns AccessDeniedException.
        Service-linked analyzers enable Amazon Web Services services to create and manage analyzers on behalf of
        customers. The lifecycle of these analyzers is managed by the calling service.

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
        return unwrap(
            await self._with_raw_response.create_service_linked_analyzer(body=body, request_options=request_options)
        )

    async def delete_service_linked_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a service-linked analyzer. This operation can be invoked by both authorized Amazon Web Services
        services and customers. When invoked by a customer, IAM Access Analyzer performs a callback to the managing
        service to verify whether the analyzer is still in use and can be deleted. If the service indicates the analyzer
        is still in use, the deletion is rejected with ConflictException.

        Args:
            analyzer_name: The name of the service-linked analyzer to delete. Service-linked analyzer names follow the
                format _AccessAnalyzerFor{ServiceName}-{Id}.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_service_linked_analyzer(
                analyzer_name, client_token=client_token, request_options=request_options
            ),
        )

    async def generate_finding_recommendation(
        self, id_: str, analyzer_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Creates a recommendation for an unused permissions finding.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.generate_finding_recommendation(
                id_, analyzer_arn, request_options=request_options
            ),
        )

    async def get_finding_recommendation(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingRecommendationResponse:
        """Retrieves information about a finding recommendation for the specified analyzer.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_finding_recommendation(
                id_, analyzer_arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def get_finding_v2(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingV2Response:
        """Retrieves information about the specified finding. GetFinding and GetFindingV2 both use
        access-analyzer:GetFinding in the Action element of an IAM policy statement. You must have permission to perform
        the access-analyzer:GetFinding action.

        Args:
            id_: The ID of the finding to retrieve.
            analyzer_arn: The ARN of the analyzer that generated the finding.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_finding_v2(
                id_, analyzer_arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_findings_v2(
        self,
        *,
        body: Findingv2Request | Findingv2RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingsV2Response:
        """Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use
        access-analyzer:ListFindings in the Action element of an IAM policy statement. You must have permission to
        perform the access-analyzer:ListFindings action. To learn about filter keys that you can use to retrieve a list
        of findings, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_findings_v2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_service_linked_analyzer(
        self,
        *,
        body: ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateServiceLinkedAnalyzerResponse, CreateServiceLinkedAnalyzerErrorBody]:
        """Creates a service-linked analyzer managed by an Amazon Web Services service. This operation can only be
        invoked by authorized Amazon Web Services services. Direct customer invocation returns AccessDeniedException.
        Service-linked analyzers enable Amazon Web Services services to create and manage analyzers on behalf of
        customers. The lifecycle of these analyzers is managed by the calling service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/service-linked-analyzer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateServiceLinkedAnalyzerResponse],
            error_mapper=create_service_linked_analyzer_error_mapper,
            request_options=request_options,
        )

    def delete_service_linked_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteServiceLinkedAnalyzerErrorBody]:
        """Deletes a service-linked analyzer. This operation can be invoked by both authorized Amazon Web Services
        services and customers. When invoked by a customer, IAM Access Analyzer performs a callback to the managing
        service to verify whether the analyzer is still in use and can be deleted. If the service indicates the analyzer
        is still in use, the deletion is rejected with ConflictException.

        Args:
            analyzer_name: The name of the service-linked analyzer to delete. Service-linked analyzer names follow the
                format _AccessAnalyzerFor{ServiceName}-{Id}.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/service-linked-analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_service_linked_analyzer_error_mapper,
            request_options=request_options,
        )

    def generate_finding_recommendation(
        self, id_: str, analyzer_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, GenerateFindingRecommendationErrorBody]:
        """Creates a recommendation for an unused permissions finding.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recommendation/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str]("analyzerArn", analyzer_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=generate_finding_recommendation_error_mapper,
            request_options=request_options,
        )

    def get_finding_recommendation(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingRecommendationResponse, GetFindingRecommendationErrorBody]:
        """Retrieves information about a finding recommendation for the specified analyzer.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recommendation/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("analyzerArn", analyzer_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingRecommendationResponse],
            error_mapper=get_finding_recommendation_error_mapper,
            request_options=request_options,
        )

    def get_finding_v2(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingV2Response, GetFindingV2ErrorBody]:
        """Retrieves information about the specified finding. GetFinding and GetFindingV2 both use
        access-analyzer:GetFinding in the Action element of an IAM policy statement. You must have permission to perform
        the access-analyzer:GetFinding action.

        Args:
            id_: The ID of the finding to retrieve.
            analyzer_arn: The ARN of the analyzer that generated the finding.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findingv2/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("analyzerArn", analyzer_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingV2Response],
            error_mapper=get_finding_v2_error_mapper,
            request_options=request_options,
        )

    def list_findings_v2(
        self,
        *,
        body: Findingv2Request | Findingv2RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsV2Response, ListFindingsV2ErrorBody]:
        """Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use
        access-analyzer:ListFindings in the Action element of an IAM policy statement. You must have permission to
        perform the access-analyzer:ListFindings action. To learn about filter keys that you can use to retrieve a list
        of findings, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findingv2"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Findingv2Request | Findingv2RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingsV2Response],
            error_mapper=list_findings_v2_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_service_linked_analyzer(
        self,
        *,
        body: ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateServiceLinkedAnalyzerResponse, CreateServiceLinkedAnalyzerErrorBody]:
        """Creates a service-linked analyzer managed by an Amazon Web Services service. This operation can only be
        invoked by authorized Amazon Web Services services. Direct customer invocation returns AccessDeniedException.
        Service-linked analyzers enable Amazon Web Services services to create and manage analyzers on behalf of
        customers. The lifecycle of these analyzers is managed by the calling service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/service-linked-analyzer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceLinkedAnalyzerRequest | ServiceLinkedAnalyzerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateServiceLinkedAnalyzerResponse],
            error_mapper=create_service_linked_analyzer_error_mapper,
            request_options=request_options,
        )

    async def delete_service_linked_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteServiceLinkedAnalyzerErrorBody]:
        """Deletes a service-linked analyzer. This operation can be invoked by both authorized Amazon Web Services
        services and customers. When invoked by a customer, IAM Access Analyzer performs a callback to the managing
        service to verify whether the analyzer is still in use and can be deleted. If the service indicates the analyzer
        is still in use, the deletion is rejected with ConflictException.

        Args:
            analyzer_name: The name of the service-linked analyzer to delete. Service-linked analyzer names follow the
                format _AccessAnalyzerFor{ServiceName}-{Id}.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/service-linked-analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_service_linked_analyzer_error_mapper,
            request_options=request_options,
        )

    async def generate_finding_recommendation(
        self, id_: str, analyzer_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, GenerateFindingRecommendationErrorBody]:
        """Creates a recommendation for an unused permissions finding.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recommendation/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str]("analyzerArn", analyzer_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=generate_finding_recommendation_error_mapper,
            request_options=request_options,
        )

    async def get_finding_recommendation(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingRecommendationResponse, GetFindingRecommendationErrorBody]:
        """Retrieves information about a finding recommendation for the specified analyzer.

        Args:
            id_: The unique ID for the finding recommendation.
            analyzer_arn: The ARN of the analyzer used to generate the finding recommendation.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recommendation/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("analyzerArn", analyzer_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingRecommendationResponse],
            error_mapper=get_finding_recommendation_error_mapper,
            request_options=request_options,
        )

    async def get_finding_v2(
        self,
        id_: str,
        analyzer_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingV2Response, GetFindingV2ErrorBody]:
        """Retrieves information about the specified finding. GetFinding and GetFindingV2 both use
        access-analyzer:GetFinding in the Action element of an IAM policy statement. You must have permission to perform
        the access-analyzer:GetFinding action.

        Args:
            id_: The ID of the finding to retrieve.
            analyzer_arn: The ARN of the analyzer that generated the finding.
            max_results: The maximum number of results to return in the response.
            next_token: A token used for pagination of results returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findingv2/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("analyzerArn", analyzer_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingV2Response],
            error_mapper=get_finding_v2_error_mapper,
            request_options=request_options,
        )

    async def list_findings_v2(
        self,
        *,
        body: Findingv2Request | Findingv2RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsV2Response, ListFindingsV2ErrorBody]:
        """Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use
        access-analyzer:ListFindings in the Action element of an IAM policy statement. You must have permission to
        perform the access-analyzer:ListFindings action. To learn about filter keys that you can use to retrieve a list
        of findings, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findingv2"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Findingv2Request | Findingv2RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingsV2Response],
            error_mapper=list_findings_v2_error_mapper,
            request_options=request_options,
        )
