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
from ..errors.create_analyzer_error import CreateAnalyzerErrorBody, create_analyzer_error_mapper
from ..errors.create_archive_rule_error import CreateArchiveRuleErrorBody, create_archive_rule_error_mapper
from ..errors.delete_analyzer_error import DeleteAnalyzerErrorBody, delete_analyzer_error_mapper
from ..errors.delete_archive_rule_error import DeleteArchiveRuleErrorBody, delete_archive_rule_error_mapper
from ..errors.get_analyzer_error import GetAnalyzerErrorBody, get_analyzer_error_mapper
from ..errors.get_archive_rule_error import GetArchiveRuleErrorBody, get_archive_rule_error_mapper
from ..errors.get_findings_statistics_error import GetFindingsStatisticsErrorBody, get_findings_statistics_error_mapper
from ..errors.list_analyzers_error import ListAnalyzersErrorBody, list_analyzers_error_mapper
from ..errors.list_archive_rules_error import ListArchiveRulesErrorBody, list_archive_rules_error_mapper
from ..errors.update_analyzer_error import UpdateAnalyzerErrorBody, update_analyzer_error_mapper
from ..errors.update_archive_rule_error import UpdateArchiveRuleErrorBody, update_archive_rule_error_mapper
from ..models.analyzer_archive_rule_request import AnalyzerArchiveRuleRequest, AnalyzerArchiveRuleRequestDict
from ..models.analyzer_archive_rule_request_update_archive_rule import (
    AnalyzerArchiveRuleRequestUpdateArchiveRule,
    AnalyzerArchiveRuleRequestUpdateArchiveRuleDict,
)
from ..models.analyzer_findings_statistics_request import (
    AnalyzerFindingsStatisticsRequest,
    AnalyzerFindingsStatisticsRequestDict,
)
from ..models.analyzer_request import AnalyzerRequest, AnalyzerRequestDict
from ..models.create_analyzer_response import CreateAnalyzerResponse
from ..models.get_analyzer_response import GetAnalyzerResponse
from ..models.get_archive_rule_response import GetArchiveRuleResponse
from ..models.get_findings_statistics_response import GetFindingsStatisticsResponse
from ..models.list_analyzers_response import ListAnalyzersResponse
from ..models.list_archive_rules_response import ListArchiveRulesResponse
from ..models.update_analyzer_response import UpdateAnalyzerResponse, UpdateAnalyzerResponseDict
from ..server.server import Server


class Analyzer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnalyzerWithRawResponse(client, server, auth)

    def create_analyzer(
        self,
        *,
        body: AnalyzerRequest | AnalyzerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAnalyzerResponse:
        """Creates an analyzer for your account.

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
        return unwrap(self._with_raw_response.create_analyzer(body=body, request_options=request_options))

    def create_archive_rule(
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
            self._with_raw_response.create_archive_rule(analyzer_name, body=body, request_options=request_options)
        )

    def delete_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified analyzer. When you delete an analyzer, IAM Access Analyzer is disabled for the account
        or organization in the current or specific Region. All findings that were generated by the analyzer are deleted.
        You cannot undo this action.

        Args:
            analyzer_name: The name of the analyzer to delete.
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
            self._with_raw_response.delete_analyzer(
                analyzer_name, client_token=client_token, request_options=request_options
            ),
        )

    def delete_archive_rule(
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
            self._with_raw_response.delete_archive_rule(
                analyzer_name, rule_name, client_token=client_token, request_options=request_options
            ),
        )

    def get_analyzer(
        self, analyzer_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAnalyzerResponse:
        """Retrieves information about the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_analyzer(analyzer_name, request_options=request_options))

    def get_archive_rule(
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
            self._with_raw_response.get_archive_rule(analyzer_name, rule_name, request_options=request_options)
        )

    def get_findings_statistics(
        self,
        *,
        body: AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsStatisticsResponse:
        """Retrieves a list of aggregated finding statistics for an external access or unused access analyzer.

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
        return unwrap(self._with_raw_response.get_findings_statistics(body=body, request_options=request_options))

    def list_analyzers(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        type_: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnalyzersResponse:
        """Retrieves a list of analyzers.

        Args:
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the response.
            type_: The type of analyzer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_analyzers(
                next_token=next_token, max_results=max_results, type_=type_, request_options=request_options
            ),
        )

    def list_archive_rules(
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
            self._with_raw_response.list_archive_rules(
                analyzer_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_analyzer(
        self,
        analyzer_name: str,
        *,
        body: UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAnalyzerResponse:
        """Modifies the configuration of an existing analyzer. This action is not supported for external access
        analyzers.

        Args:
            analyzer_name: The name of the analyzer to modify.
            body: The request body.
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
            self._with_raw_response.update_analyzer(analyzer_name, body=body, request_options=request_options)
        )

    def update_archive_rule(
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
            self._with_raw_response.update_archive_rule(
                analyzer_name, rule_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AnalyzerWithRawResponse:
        return self._with_raw_response


class AsyncAnalyzer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnalyzerWithRawResponse(client, server, auth)

    async def create_analyzer(
        self,
        *,
        body: AnalyzerRequest | AnalyzerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAnalyzerResponse:
        """Creates an analyzer for your account.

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
        return unwrap(await self._with_raw_response.create_analyzer(body=body, request_options=request_options))

    async def create_archive_rule(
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
            await self._with_raw_response.create_archive_rule(analyzer_name, body=body, request_options=request_options)
        )

    async def delete_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified analyzer. When you delete an analyzer, IAM Access Analyzer is disabled for the account
        or organization in the current or specific Region. All findings that were generated by the analyzer are deleted.
        You cannot undo this action.

        Args:
            analyzer_name: The name of the analyzer to delete.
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
            await self._with_raw_response.delete_analyzer(
                analyzer_name, client_token=client_token, request_options=request_options
            ),
        )

    async def delete_archive_rule(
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
            await self._with_raw_response.delete_archive_rule(
                analyzer_name, rule_name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_analyzer(
        self, analyzer_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAnalyzerResponse:
        """Retrieves information about the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_analyzer(analyzer_name, request_options=request_options))

    async def get_archive_rule(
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
            await self._with_raw_response.get_archive_rule(analyzer_name, rule_name, request_options=request_options)
        )

    async def get_findings_statistics(
        self,
        *,
        body: AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsStatisticsResponse:
        """Retrieves a list of aggregated finding statistics for an external access or unused access analyzer.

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
        return unwrap(await self._with_raw_response.get_findings_statistics(body=body, request_options=request_options))

    async def list_analyzers(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        type_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnalyzersResponse:
        """Retrieves a list of analyzers.

        Args:
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the response.
            type_: The type of analyzer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_analyzers(
                next_token=next_token, max_results=max_results, type_=type_, request_options=request_options
            ),
        )

    async def list_archive_rules(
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
            await self._with_raw_response.list_archive_rules(
                analyzer_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_analyzer(
        self,
        analyzer_name: str,
        *,
        body: UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAnalyzerResponse:
        """Modifies the configuration of an existing analyzer. This action is not supported for external access
        analyzers.

        Args:
            analyzer_name: The name of the analyzer to modify.
            body: The request body.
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
            await self._with_raw_response.update_analyzer(analyzer_name, body=body, request_options=request_options)
        )

    async def update_archive_rule(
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
            await self._with_raw_response.update_archive_rule(
                analyzer_name, rule_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAnalyzerWithRawResponse:
        return self._with_raw_response


class AnalyzerWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_analyzer(
        self,
        *,
        body: AnalyzerRequest | AnalyzerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnalyzerResponse, CreateAnalyzerErrorBody]:
        """Creates an analyzer for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzerRequest | AnalyzerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAnalyzerResponse],
            error_mapper=create_analyzer_error_mapper,
            request_options=request_options,
        )

    def create_archive_rule(
        self,
        analyzer_name: str,
        *,
        body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateArchiveRuleErrorBody]:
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
            error_mapper=create_archive_rule_error_mapper,
            request_options=request_options,
        )

    def delete_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteAnalyzerErrorBody]:
        """Deletes the specified analyzer. When you delete an analyzer, IAM Access Analyzer is disabled for the account
        or organization in the current or specific Region. All findings that were generated by the analyzer are deleted.
        You cannot undo this action.

        Args:
            analyzer_name: The name of the analyzer to delete.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_analyzer_error_mapper,
            request_options=request_options,
        )

    def delete_archive_rule(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteArchiveRuleErrorBody]:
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
            error_mapper=delete_archive_rule_error_mapper,
            request_options=request_options,
        )

    def get_analyzer(
        self, analyzer_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnalyzerResponse, GetAnalyzerErrorBody]:
        """Retrieves information about the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAnalyzerResponse],
            error_mapper=get_analyzer_error_mapper,
            request_options=request_options,
        )

    def get_archive_rule(
        self, analyzer_name: str, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetArchiveRuleResponse, GetArchiveRuleErrorBody]:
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
            error_mapper=get_archive_rule_error_mapper,
            request_options=request_options,
        )

    def get_findings_statistics(
        self,
        *,
        body: AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]:
        """Retrieves a list of aggregated finding statistics for an external access or unused access analyzer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/analyzer/findings/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsStatisticsResponse],
            error_mapper=get_findings_statistics_error_mapper,
            request_options=request_options,
        )

    def list_analyzers(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        type_: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalyzersResponse, ListAnalyzersErrorBody]:
        """Retrieves a list of analyzers.

        Args:
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the response.
            type_: The type of analyzer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnalyzersResponse],
            error_mapper=list_analyzers_error_mapper,
            request_options=request_options,
        )

    def list_archive_rules(
        self,
        analyzer_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListArchiveRulesResponse, ListArchiveRulesErrorBody]:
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
            error_mapper=list_archive_rules_error_mapper,
            request_options=request_options,
        )

    def update_analyzer(
        self,
        analyzer_name: str,
        *,
        body: UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnalyzerResponse, UpdateAnalyzerErrorBody]:
        """Modifies the configuration of an existing analyzer. This action is not supported for external access
        analyzers.

        Args:
            analyzer_name: The name of the analyzer to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAnalyzerResponse],
            error_mapper=update_analyzer_error_mapper,
            request_options=request_options,
        )

    def update_archive_rule(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        body: (
            AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateArchiveRuleErrorBody]:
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
            error_mapper=update_archive_rule_error_mapper,
            request_options=request_options,
        )


class AsyncAnalyzerWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_analyzer(
        self,
        *,
        body: AnalyzerRequest | AnalyzerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnalyzerResponse, CreateAnalyzerErrorBody]:
        """Creates an analyzer for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzerRequest | AnalyzerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAnalyzerResponse],
            error_mapper=create_analyzer_error_mapper,
            request_options=request_options,
        )

    async def create_archive_rule(
        self,
        analyzer_name: str,
        *,
        body: AnalyzerArchiveRuleRequest | AnalyzerArchiveRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateArchiveRuleErrorBody]:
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
            error_mapper=create_archive_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_analyzer(
        self,
        analyzer_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteAnalyzerErrorBody]:
        """Deletes the specified analyzer. When you delete an analyzer, IAM Access Analyzer is disabled for the account
        or organization in the current or specific Region. All findings that were generated by the analyzer are deleted.
        You cannot undo this action.

        Args:
            analyzer_name: The name of the analyzer to delete.
            client_token: A client token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_analyzer_error_mapper,
            request_options=request_options,
        )

    async def delete_archive_rule(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteArchiveRuleErrorBody]:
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
            error_mapper=delete_archive_rule_error_mapper,
            request_options=request_options,
        )

    async def get_analyzer(
        self, analyzer_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnalyzerResponse, GetAnalyzerErrorBody]:
        """Retrieves information about the specified analyzer.

        Args:
            analyzer_name: The name of the analyzer retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAnalyzerResponse],
            error_mapper=get_analyzer_error_mapper,
            request_options=request_options,
        )

    async def get_archive_rule(
        self, analyzer_name: str, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetArchiveRuleResponse, GetArchiveRuleErrorBody]:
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
            error_mapper=get_archive_rule_error_mapper,
            request_options=request_options,
        )

    async def get_findings_statistics(
        self,
        *,
        body: AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]:
        """Retrieves a list of aggregated finding statistics for an external access or unused access analyzer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/analyzer/findings/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnalyzerFindingsStatisticsRequest | AnalyzerFindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsStatisticsResponse],
            error_mapper=get_findings_statistics_error_mapper,
            request_options=request_options,
        )

    async def list_analyzers(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        type_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalyzersResponse, ListAnalyzersErrorBody]:
        """Retrieves a list of analyzers.

        Args:
            next_token: A token used for pagination of results returned.
            max_results: The maximum number of results to return in the response.
            type_: The type of analyzer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analyzer"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnalyzersResponse],
            error_mapper=list_analyzers_error_mapper,
            request_options=request_options,
        )

    async def list_archive_rules(
        self,
        analyzer_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListArchiveRulesResponse, ListArchiveRulesErrorBody]:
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
            error_mapper=list_archive_rules_error_mapper,
            request_options=request_options,
        )

    async def update_analyzer(
        self,
        analyzer_name: str,
        *,
        body: UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnalyzerResponse, UpdateAnalyzerErrorBody]:
        """Modifies the configuration of an existing analyzer. This action is not supported for external access
        analyzers.

        Args:
            analyzer_name: The name of the analyzer to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/analyzer/{analyzerName}"),
            path_params=[param[str]("analyzerName", analyzer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAnalyzerResponse | UpdateAnalyzerResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAnalyzerResponse],
            error_mapper=update_analyzer_error_mapper,
            request_options=request_options,
        )

    async def update_archive_rule(
        self,
        analyzer_name: str,
        rule_name: str,
        *,
        body: (
            AnalyzerArchiveRuleRequestUpdateArchiveRule | AnalyzerArchiveRuleRequestUpdateArchiveRuleDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateArchiveRuleErrorBody]:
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
            error_mapper=update_archive_rule_error_mapper,
            request_options=request_options,
        )
