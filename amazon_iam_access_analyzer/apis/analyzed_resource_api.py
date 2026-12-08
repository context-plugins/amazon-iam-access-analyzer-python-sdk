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
from ..errors.get_analyzed_resource_error import GetAnalyzedResourceErrorBody, get_analyzed_resource_error_mapper
from ..errors.list_analyzed_resources_error import ListAnalyzedResourcesErrorBody, list_analyzed_resources_error_mapper
from ..models.analyzed_resource_request import AnalyzedResourceRequest, AnalyzedResourceRequestDict
from ..models.get_analyzed_resource_response import GetAnalyzedResourceResponse
from ..models.list_analyzed_resources_response import ListAnalyzedResourcesResponse
from ..server.server import Server


class AnalyzedResourceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnalyzedResourceApiWithRawResponse(client, server, auth)

    def get_analyzed_resource(
        self, analyzer_arn: str, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAnalyzedResourceResponse:
        """Retrieves information about a resource that was analyzed. This action is supported only for external access
        analyzers.

        Args:
            analyzer_arn: The ARN of the analyzer to retrieve information from.
            resource_arn: The ARN of the resource to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_analyzed_resource(analyzer_arn, resource_arn, request_options=request_options)
        )

    def list_analyzed_resources(
        self,
        *,
        body: AnalyzedResourceRequest | AnalyzedResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnalyzedResourcesResponse:
        """Retrieves a list of resources of the specified type that have been analyzed by the specified analyzer.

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
        return unwrap(self._with_raw_response.list_analyzed_resources(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AnalyzedResourceApiWithRawResponse:
        return self._with_raw_response


class AsyncAnalyzedResourceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnalyzedResourceApiWithRawResponse(client, server, auth)

    async def get_analyzed_resource(
        self, analyzer_arn: str, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAnalyzedResourceResponse:
        """Retrieves information about a resource that was analyzed. This action is supported only for external access
        analyzers.

        Args:
            analyzer_arn: The ARN of the analyzer to retrieve information from.
            resource_arn: The ARN of the resource to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_analyzed_resource(
                analyzer_arn, resource_arn, request_options=request_options
            ),
        )

    async def list_analyzed_resources(
        self,
        *,
        body: AnalyzedResourceRequest | AnalyzedResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnalyzedResourcesResponse:
        """Retrieves a list of resources of the specified type that have been analyzed by the specified analyzer.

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
        return unwrap(await self._with_raw_response.list_analyzed_resources(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAnalyzedResourceApiWithRawResponse:
        return self._with_raw_response


class AnalyzedResourceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_analyzed_resource(
        self, analyzer_arn: str, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnalyzedResourceResponse, GetAnalyzedResourceErrorBody]:
        """Retrieves information about a resource that was analyzed. This action is supported only for external access
        analyzers.

        Args:
            analyzer_arn: The ARN of the analyzer to retrieve information from.
            resource_arn: The ARN of the resource to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzed-resource"),
            query_params=[param[str]("analyzerArn", analyzer_arn), param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAnalyzedResourceResponse],
            error_mapper=get_analyzed_resource_error_mapper,
            request_options=request_options,
        )

    def list_analyzed_resources(
        self,
        *,
        body: AnalyzedResourceRequest | AnalyzedResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalyzedResourcesResponse, ListAnalyzedResourcesErrorBody]:
        """Retrieves a list of resources of the specified type that have been analyzed by the specified analyzer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/analyzed-resource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzedResourceRequest | AnalyzedResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnalyzedResourcesResponse],
            error_mapper=list_analyzed_resources_error_mapper,
            request_options=request_options,
        )


class AsyncAnalyzedResourceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_analyzed_resource(
        self, analyzer_arn: str, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnalyzedResourceResponse, GetAnalyzedResourceErrorBody]:
        """Retrieves information about a resource that was analyzed. This action is supported only for external access
        analyzers.

        Args:
            analyzer_arn: The ARN of the analyzer to retrieve information from.
            resource_arn: The ARN of the resource to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzed-resource"),
            query_params=[param[str]("analyzerArn", analyzer_arn), param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAnalyzedResourceResponse],
            error_mapper=get_analyzed_resource_error_mapper,
            request_options=request_options,
        )

    async def list_analyzed_resources(
        self,
        *,
        body: AnalyzedResourceRequest | AnalyzedResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalyzedResourcesResponse, ListAnalyzedResourcesErrorBody]:
        """Retrieves a list of resources of the specified type that have been analyzed by the specified analyzer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/analyzed-resource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzedResourceRequest | AnalyzedResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnalyzedResourcesResponse],
            error_mapper=list_analyzed_resources_error_mapper,
            request_options=request_options,
        )
