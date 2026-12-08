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
from ..errors.start_resource_scan_error import StartResourceScanErrorBody, start_resource_scan_error_mapper
from ..models.resource_scan_request import ResourceScanRequest, ResourceScanRequestDict
from ..server.server import Server


class Resource:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourceWithRawResponse(client, server, auth)

    def start_resource_scan(
        self,
        *,
        body: ResourceScanRequest | ResourceScanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Immediately starts a scan of the policies applied to the specified resource. This action is supported only
        for external access analyzers.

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
        return unwrap(self._with_raw_response.start_resource_scan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourceWithRawResponse:
        return self._with_raw_response


class AsyncResource:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourceWithRawResponse(client, server, auth)

    async def start_resource_scan(
        self,
        *,
        body: ResourceScanRequest | ResourceScanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Immediately starts a scan of the policies applied to the specified resource. This action is supported only
        for external access analyzers.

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
        return unwrap(await self._with_raw_response.start_resource_scan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourceWithRawResponse:
        return self._with_raw_response


class ResourceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def start_resource_scan(
        self,
        *,
        body: ResourceScanRequest | ResourceScanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, StartResourceScanErrorBody]:
        """Immediately starts a scan of the policies applied to the specified resource. This action is supported only
        for external access analyzers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/resource/scan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceScanRequest | ResourceScanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=start_resource_scan_error_mapper,
            request_options=request_options,
        )


class AsyncResourceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def start_resource_scan(
        self,
        *,
        body: ResourceScanRequest | ResourceScanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, StartResourceScanErrorBody]:
        """Immediately starts a scan of the policies applied to the specified resource. This action is supported only
        for external access analyzers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/resource/scan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceScanRequest | ResourceScanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=start_resource_scan_error_mapper,
            request_options=request_options,
        )
