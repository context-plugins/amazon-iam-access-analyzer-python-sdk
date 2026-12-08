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
from ..errors.apply_archive_rule_error import ApplyArchiveRuleErrorBody, apply_archive_rule_error_mapper
from ..errors.create_archive_rule2_error import CreateArchiveRule2ErrorBody, create_archive_rule2_error_mapper
from ..errors.delete_archive_rule2_error import DeleteArchiveRule2ErrorBody, delete_archive_rule2_error_mapper
from ..errors.get_archive_rule2_error import GetArchiveRule2ErrorBody, get_archive_rule2_error_mapper
from ..errors.list_archive_rules2_error import ListArchiveRules2ErrorBody, list_archive_rules2_error_mapper
from ..errors.update_archive_rule2_error import UpdateArchiveRule2ErrorBody, update_archive_rule2_error_mapper
from ..models.analyzer_archive_rule_request import AnalyzerArchiveRuleRequest, AnalyzerArchiveRuleRequestDict
from ..models.analyzer_archive_rule_request_update_archive_rule import (
    AnalyzerArchiveRuleRequestUpdateArchiveRule,
    AnalyzerArchiveRuleRequestUpdateArchiveRuleDict,
)
from ..models.archive_rule_request import ArchiveRuleRequest, ArchiveRuleRequestDict
from ..models.get_archive_rule_response import GetArchiveRuleResponse
from ..models.list_archive_rules_response import ListArchiveRulesResponse
from ..server.server import Server


class ArchiveRule:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ArchiveRuleWithRawResponse(client, server, auth)

    def apply_archive_rule(
        self,
        *,
        body: ArchiveRuleRequest | ArchiveRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Retroactively applies the archive rule to existing findings that meet the archive rule criteria.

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
        return unwrap(self._with_raw_response.apply_archive_rule(body=body, request_options=request_options))

    def create_archive_rule2(
        self,
        analyzer_name: str,
        *,
        body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Creates an archive rule for the specified analyzer. Archive rules automatically archive new findings that
        meet the criteria you define when you create the rule. To learn about filter keys that you can use to create an
        archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the created analyzer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_archive_rule2(analyzer_name, body=body, request_options=request_options)
        )

    def delete_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer that associated with the archive rule to delete.
            rule_name: The name of the rule to delete.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_archive_rule2(
                analyzer_name, rule_name, client_token=client_token, request_options=request_options
            ),
        )

    def get_archive_rule2(
        self, analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetArchiveRuleResponse:
        """Retrieves information about an archive rule. To learn about filter keys that you can use to create an archive
        rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            rule_name: The name of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_archive_rule2(analyzer_name, rule_name, request_options=request_options)
        )

    def list_archive_rules2(
        self,
        analyzer_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListArchiveRulesResponse:
        """Retrieves a list of archive rules created for the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_archive_rules2(
                analyzer_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        body: (
            AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the criteria and values for the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer to update the archive rules for.
            rule_name: The name of the rule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_archive_rule2(
                analyzer_name, rule_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ArchiveRuleWithRawResponse:
        return self._with_raw_response


class AsyncArchiveRule:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncArchiveRuleWithRawResponse(client, server, auth)

    async def apply_archive_rule(
        self,
        *,
        body: ArchiveRuleRequest | ArchiveRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Retroactively applies the archive rule to existing findings that meet the archive rule criteria.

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
        return unwrap(await self._with_raw_response.apply_archive_rule(body=body, request_options=request_options))

    async def create_archive_rule2(
        self,
        analyzer_name: str,
        *,
        body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Creates an archive rule for the specified analyzer. Archive rules automatically archive new findings that
        meet the criteria you define when you create the rule. To learn about filter keys that you can use to create an
        archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the created analyzer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_archive_rule2(
                analyzer_name, body=body, request_options=request_options
            ),
        )

    async def delete_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer that associated with the archive rule to delete.
            rule_name: The name of the rule to delete.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_archive_rule2(
                analyzer_name, rule_name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_archive_rule2(
        self, analyzer_name: str, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetArchiveRuleResponse:
        """Retrieves information about an archive rule. To learn about filter keys that you can use to create an archive
        rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            rule_name: The name of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_archive_rule2(analyzer_name, rule_name, request_options=request_options)
        )

    async def list_archive_rules2(
        self,
        analyzer_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListArchiveRulesResponse:
        """Retrieves a list of archive rules created for the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_archive_rules2(
                analyzer_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        body: (
            AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the criteria and values for the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer to update the archive rules for.
            rule_name: The name of the rule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_archive_rule2(
                analyzer_name, rule_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncArchiveRuleWithRawResponse:
        return self._with_raw_response


class ArchiveRuleWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def apply_archive_rule(
        self,
        *,
        body: ArchiveRuleRequest | ArchiveRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ApplyArchiveRuleErrorBody]:
        """Retroactively applies the archive rule to existing findings that meet the archive rule criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/archive-rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ArchiveRuleRequest | ArchiveRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=apply_archive_rule_error_mapper,
            request_options=request_options,
        )

    def create_archive_rule2(
        self,
        analyzer_name: str,
        *,
        body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateArchiveRule2ErrorBody]:
        """Creates an archive rule for the specified analyzer. Archive rules automatically archive new findings that
        meet the criteria you define when you create the rule. To learn about filter keys that you can use to create an
        archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the created analyzer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=create_archive_rule2_error_mapper,
            request_options=request_options,
        )

    def delete_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteArchiveRule2ErrorBody]:
        """Deletes the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer that associated with the archive rule to delete.
            rule_name: The name of the rule to delete.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule/{ruleName}"),
            path_params=[param[str]("analyzerName", analyzer_name), param[str]("ruleName", rule_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_archive_rule2_error_mapper,
            request_options=request_options,
        )

    def get_archive_rule2(
        self, analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetArchiveRuleResponse, GetArchiveRule2ErrorBody]:
        """Retrieves information about an archive rule. To learn about filter keys that you can use to create an archive
        rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            rule_name: The name of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule/{ruleName}"),
            path_params=[param[str]("analyzerName", analyzer_name), param[str]("ruleName", rule_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetArchiveRuleResponse],
            error_mapper=get_archive_rule2_error_mapper,
            request_options=request_options,
        )

    def list_archive_rules2(
        self,
        analyzer_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListArchiveRulesResponse, ListArchiveRules2ErrorBody]:
        """Retrieves a list of archive rules created for the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListArchiveRulesResponse],
            error_mapper=list_archive_rules2_error_mapper,
            request_options=request_options,
        )

    def update_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        body: (
            AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateArchiveRule2ErrorBody]:
        """Updates the criteria and values for the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer to update the archive rules for.
            rule_name: The name of the rule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule/{ruleName}"),
            path_params=[param[str]("analyzerName", analyzer_name), param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_archive_rule2_error_mapper,
            request_options=request_options,
        )


class AsyncArchiveRuleWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def apply_archive_rule(
        self,
        *,
        body: ArchiveRuleRequest | ArchiveRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ApplyArchiveRuleErrorBody]:
        """Retroactively applies the archive rule to existing findings that meet the archive rule criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/archive-rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ArchiveRuleRequest | ArchiveRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=apply_archive_rule_error_mapper,
            request_options=request_options,
        )

    async def create_archive_rule2(
        self,
        analyzer_name: str,
        *,
        body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateArchiveRule2ErrorBody]:
        """Creates an archive rule for the specified analyzer. Archive rules automatically archive new findings that
        meet the criteria you define when you create the rule. To learn about filter keys that you can use to create an
        archive rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the created analyzer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=create_archive_rule2_error_mapper,
            request_options=request_options,
        )

    async def delete_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteArchiveRule2ErrorBody]:
        """Deletes the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer that associated with the archive rule to delete.
            rule_name: The name of the rule to delete.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule/{ruleName}"),
            path_params=[param[str]("analyzerName", analyzer_name), param[str]("ruleName", rule_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_archive_rule2_error_mapper,
            request_options=request_options,
        )

    async def get_archive_rule2(
        self, analyzer_name: str, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetArchiveRuleResponse, GetArchiveRule2ErrorBody]:
        """Retrieves information about an archive rule. To learn about filter keys that you can use to create an archive
        rule, see IAM Access Analyzer filter keys in the IAM User Guide.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            rule_name: The name of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule/{ruleName}"),
            path_params=[param[str]("analyzerName", analyzer_name), param[str]("ruleName", rule_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetArchiveRuleResponse],
            error_mapper=get_archive_rule2_error_mapper,
            request_options=request_options,
        )

    async def list_archive_rules2(
        self,
        analyzer_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListArchiveRulesResponse, ListArchiveRules2ErrorBody]:
        """Retrieves a list of archive rules created for the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer to retrieve rules from.
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListArchiveRulesResponse],
            error_mapper=list_archive_rules2_error_mapper,
            request_options=request_options,
        )

    async def update_archive_rule2(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        body: (
            AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateArchiveRule2ErrorBody]:
        """Updates the criteria and values for the specified archive rule.

        Args:
            analyzer_name: The name of the analyzer to update the archive rules for.
            rule_name: The name of the rule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer/{analyzerName}/archive-rule/{ruleName}"),
            path_params=[param[str]("analyzerName", analyzer_name), param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_archive_rule2_error_mapper,
            request_options=request_options,
        )
