from .access import Access, AccessDict
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .access_preview import AccessPreview, AccessPreviewDict
from .access_preview_finding import AccessPreviewFinding, AccessPreviewFindingDict
from .access_preview_request import AccessPreviewRequest, AccessPreviewRequestDict
from .access_preview_request_list_access_preview_findings import (
    AccessPreviewRequestListAccessPreviewFindings,
    AccessPreviewRequestListAccessPreviewFindingsDict,
)
from .access_preview_status_reason import AccessPreviewStatusReason, AccessPreviewStatusReasonDict
from .access_preview_summary import AccessPreviewSummary, AccessPreviewSummaryDict
from .acl_grantee import AclGrantee, AclGranteeDict
from .analysis_rule import AnalysisRule, AnalysisRuleDict
from .analysis_rule_criteria import AnalysisRuleCriteria, AnalysisRuleCriteriaDict
from .analyzed_resource import AnalyzedResource, AnalyzedResourceDict
from .analyzed_resource_request import AnalyzedResourceRequest, AnalyzedResourceRequestDict
from .analyzed_resource_summary import AnalyzedResourceSummary, AnalyzedResourceSummaryDict
from .analyzer_archive_rule_request import AnalyzerArchiveRuleRequest, AnalyzerArchiveRuleRequestDict
from .analyzer_archive_rule_request_update_archive_rule import (
    AnalyzerArchiveRuleRequestUpdateArchiveRule,
    AnalyzerArchiveRuleRequestUpdateArchiveRuleDict,
)
from .analyzer_configuration import AnalyzerConfiguration, AnalyzerConfigurationDict
from .analyzer_findings_statistics_request import (
    AnalyzerFindingsStatisticsRequest,
    AnalyzerFindingsStatisticsRequestDict,
)
from .analyzer_request import AnalyzerRequest, AnalyzerRequestDict
from .analyzer_summary import AnalyzerSummary, AnalyzerSummaryDict
from .archive_rule_request import ArchiveRuleRequest, ArchiveRuleRequestDict
from .archive_rule_summary import ArchiveRuleSummary, ArchiveRuleSummaryDict
from .check_access_not_granted_response import CheckAccessNotGrantedResponse, CheckAccessNotGrantedResponseDict
from .check_no_new_access_response import CheckNoNewAccessResponse, CheckNoNewAccessResponseDict
from .check_no_public_access_response import CheckNoPublicAccessResponse, CheckNoPublicAccessResponseDict
from .cloud_trail_details import CloudTrailDetails, CloudTrailDetailsDict
from .cloud_trail_properties import CloudTrailProperties, CloudTrailPropertiesDict
from .configuration import Configuration, ConfigurationDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .create_access_preview_response import CreateAccessPreviewResponse, CreateAccessPreviewResponseDict
from .create_analyzer_response import CreateAnalyzerResponse, CreateAnalyzerResponseDict
from .create_service_linked_analyzer_response import (
    CreateServiceLinkedAnalyzerResponse,
    CreateServiceLinkedAnalyzerResponseDict,
)
from .criterion import Criterion, CriterionDict
from .dynamodb_stream_configuration import DynamodbStreamConfiguration, DynamodbStreamConfigurationDict
from .dynamodb_table_configuration import DynamodbTableConfiguration, DynamodbTableConfigurationDict
from .ebs_snapshot_configuration import EbsSnapshotConfiguration, EbsSnapshotConfigurationDict
from .ecr_repository_configuration import EcrRepositoryConfiguration, EcrRepositoryConfigurationDict
from .efs_file_system_configuration import EfsFileSystemConfiguration, EfsFileSystemConfigurationDict
from .external_access_details import ExternalAccessDetails, ExternalAccessDetailsDict
from .external_access_findings_statistics import ExternalAccessFindingsStatistics, ExternalAccessFindingsStatisticsDict
from .finding import Finding, FindingDict
from .finding_aggregation_account_details import FindingAggregationAccountDetails, FindingAggregationAccountDetailsDict
from .finding_details import FindingDetails, FindingDetailsDict
from .finding_request import FindingRequest, FindingRequestDict
from .finding_request_update_findings import FindingRequestUpdateFindings, FindingRequestUpdateFindingsDict
from .finding_source import FindingSource, FindingSourceDict
from .finding_source_detail import FindingSourceDetail, FindingSourceDetailDict
from .finding_summary import FindingSummary, FindingSummaryDict
from .finding_summary_v2 import FindingSummaryV2, FindingSummaryV2Dict
from .findings_statistics import FindingsStatistics, FindingsStatisticsDict
from .findingv2_request import Findingv2Request, Findingv2RequestDict
from .generated_policy import GeneratedPolicy, GeneratedPolicyDict
from .generated_policy_properties import GeneratedPolicyProperties, GeneratedPolicyPropertiesDict
from .generated_policy_result import GeneratedPolicyResult, GeneratedPolicyResultDict
from .get_access_preview_response import GetAccessPreviewResponse, GetAccessPreviewResponseDict
from .get_analyzed_resource_response import GetAnalyzedResourceResponse, GetAnalyzedResourceResponseDict
from .get_analyzer_response import GetAnalyzerResponse, GetAnalyzerResponseDict
from .get_archive_rule_response import GetArchiveRuleResponse, GetArchiveRuleResponseDict
from .get_finding_recommendation_response import GetFindingRecommendationResponse, GetFindingRecommendationResponseDict
from .get_finding_response import GetFindingResponse, GetFindingResponseDict
from .get_finding_v2_response import GetFindingV2Response, GetFindingV2ResponseDict
from .get_findings_statistics_response import GetFindingsStatisticsResponse, GetFindingsStatisticsResponseDict
from .get_generated_policy_response import GetGeneratedPolicyResponse, GetGeneratedPolicyResponseDict
from .iam_role_configuration import IamRoleConfiguration, IamRoleConfigurationDict
from .inline_archive_rule import InlineArchiveRule, InlineArchiveRuleDict
from .internal_access_analysis_rule import InternalAccessAnalysisRule, InternalAccessAnalysisRuleDict
from .internal_access_analysis_rule_criteria import (
    InternalAccessAnalysisRuleCriteria,
    InternalAccessAnalysisRuleCriteriaDict,
)
from .internal_access_configuration import InternalAccessConfiguration, InternalAccessConfigurationDict
from .internal_access_details import InternalAccessDetails, InternalAccessDetailsDict
from .internal_access_findings_statistics import InternalAccessFindingsStatistics, InternalAccessFindingsStatisticsDict
from .internal_access_resource_type_details import (
    InternalAccessResourceTypeDetails,
    InternalAccessResourceTypeDetailsDict,
)
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .invalid_parameter_exception import InvalidParameterException, InvalidParameterExceptionDict
from .invalid_parameter_exception_error import InvalidParameterExceptionError, InvalidParameterExceptionErrorDict
from .job_details import JobDetails, JobDetailsDict
from .job_error import JobError, JobErrorDict
from .kms_grant_configuration import KmsGrantConfiguration, KmsGrantConfigurationDict
from .kms_grant_constraints import KmsGrantConstraints, KmsGrantConstraintsDict
from .kms_key_configuration import KmsKeyConfiguration, KmsKeyConfigurationDict
from .list_access_preview_findings_response import (
    ListAccessPreviewFindingsResponse,
    ListAccessPreviewFindingsResponseDict,
)
from .list_access_previews_response import ListAccessPreviewsResponse, ListAccessPreviewsResponseDict
from .list_analyzed_resources_response import ListAnalyzedResourcesResponse, ListAnalyzedResourcesResponseDict
from .list_analyzers_response import ListAnalyzersResponse, ListAnalyzersResponseDict
from .list_archive_rules_response import ListArchiveRulesResponse, ListArchiveRulesResponseDict
from .list_findings_response import ListFindingsResponse, ListFindingsResponseDict
from .list_findings_v2_response import ListFindingsV2Response, ListFindingsV2ResponseDict
from .list_policy_generations_response import ListPolicyGenerationsResponse, ListPolicyGenerationsResponseDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .location import Location, LocationDict
from .network_origin_configuration import NetworkOriginConfiguration, NetworkOriginConfigurationDict
from .path_element import PathElement, PathElementDict
from .policy_check_access_not_granted_request import (
    PolicyCheckAccessNotGrantedRequest,
    PolicyCheckAccessNotGrantedRequestDict,
)
from .policy_check_no_new_access_request import PolicyCheckNoNewAccessRequest, PolicyCheckNoNewAccessRequestDict
from .policy_check_no_public_access_request import (
    PolicyCheckNoPublicAccessRequest,
    PolicyCheckNoPublicAccessRequestDict,
)
from .policy_generation import PolicyGeneration, PolicyGenerationDict
from .policy_generation_details import PolicyGenerationDetails, PolicyGenerationDetailsDict
from .policy_generation_request import PolicyGenerationRequest, PolicyGenerationRequestDict
from .policy_validation_request import PolicyValidationRequest, PolicyValidationRequestDict
from .position import Position, PositionDict
from .rds_db_cluster_snapshot_attribute_value import (
    RdsDbClusterSnapshotAttributeValue,
    RdsDbClusterSnapshotAttributeValueDict,
)
from .rds_db_cluster_snapshot_configuration import (
    RdsDbClusterSnapshotConfiguration,
    RdsDbClusterSnapshotConfigurationDict,
)
from .rds_db_snapshot_attribute_value import RdsDbSnapshotAttributeValue, RdsDbSnapshotAttributeValueDict
from .rds_db_snapshot_configuration import RdsDbSnapshotConfiguration, RdsDbSnapshotConfigurationDict
from .reason_summary import ReasonSummary, ReasonSummaryDict
from .recommendation_error import RecommendationError, RecommendationErrorDict
from .recommended_step import RecommendedStep, RecommendedStepDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .resource_scan_request import ResourceScanRequest, ResourceScanRequestDict
from .resource_type_details import ResourceTypeDetails, ResourceTypeDetailsDict
from .s3_access_point_configuration import S3AccessPointConfiguration, S3AccessPointConfigurationDict
from .s3_bucket_acl_grant_configuration import S3BucketAclGrantConfiguration, S3BucketAclGrantConfigurationDict
from .s3_bucket_configuration import S3BucketConfiguration, S3BucketConfigurationDict
from .s3_express_directory_access_point_configuration import (
    S3ExpressDirectoryAccessPointConfiguration,
    S3ExpressDirectoryAccessPointConfigurationDict,
)
from .s3_express_directory_bucket_configuration import (
    S3ExpressDirectoryBucketConfiguration,
    S3ExpressDirectoryBucketConfigurationDict,
)
from .s3_public_access_block_configuration import S3PublicAccessBlockConfiguration, S3PublicAccessBlockConfigurationDict
from .secrets_manager_secret_configuration import (
    SecretsManagerSecretConfiguration,
    SecretsManagerSecretConfigurationDict,
)
from .service_linked_analyzer_request import ServiceLinkedAnalyzerRequest, ServiceLinkedAnalyzerRequestDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .sns_topic_configuration import SnsTopicConfiguration, SnsTopicConfigurationDict
from .sort_criteria import SortCriteria, SortCriteriaDict
from .span import Span, SpanDict
from .sqs_queue_configuration import SqsQueueConfiguration, SqsQueueConfigurationDict
from .start_policy_generation_response import StartPolicyGenerationResponse, StartPolicyGenerationResponseDict
from .status_reason import StatusReason, StatusReasonDict
from .substring import Substring, SubstringDict
from .tags_request import TagsRequest, TagsRequestDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .trail import Trail, TrailDict
from .trail_properties import TrailProperties, TrailPropertiesDict
from .unprocessable_entity_exception import UnprocessableEntityException, UnprocessableEntityExceptionDict
from .unprocessable_entity_exception_error import (
    UnprocessableEntityExceptionError,
    UnprocessableEntityExceptionErrorDict,
)
from .unused_access_configuration import UnusedAccessConfiguration, UnusedAccessConfigurationDict
from .unused_access_findings_statistics import UnusedAccessFindingsStatistics, UnusedAccessFindingsStatisticsDict
from .unused_access_type_statistics import UnusedAccessTypeStatistics, UnusedAccessTypeStatisticsDict
from .unused_action import UnusedAction, UnusedActionDict
from .unused_iam_role_details import UnusedIamRoleDetails, UnusedIamRoleDetailsDict
from .unused_iam_user_access_key_details import UnusedIamUserAccessKeyDetails, UnusedIamUserAccessKeyDetailsDict
from .unused_iam_user_password_details import UnusedIamUserPasswordDetails, UnusedIamUserPasswordDetailsDict
from .unused_permission_details import UnusedPermissionDetails, UnusedPermissionDetailsDict
from .unused_permissions_recommended_step import UnusedPermissionsRecommendedStep, UnusedPermissionsRecommendedStepDict
from .update_analyzer_response import UpdateAnalyzerResponse, UpdateAnalyzerResponseDict
from .validate_policy_finding import ValidatePolicyFinding, ValidatePolicyFindingDict
from .validate_policy_response import ValidatePolicyResponse, ValidatePolicyResponseDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict

__all__ = [
    "Access",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AccessDict",
    "AccessPreview",
    "AccessPreviewDict",
    "AccessPreviewFinding",
    "AccessPreviewFindingDict",
    "AccessPreviewRequest",
    "AccessPreviewRequestDict",
    "AccessPreviewRequestListAccessPreviewFindings",
    "AccessPreviewRequestListAccessPreviewFindingsDict",
    "AccessPreviewStatusReason",
    "AccessPreviewStatusReasonDict",
    "AccessPreviewSummary",
    "AccessPreviewSummaryDict",
    "AclGrantee",
    "AclGranteeDict",
    "AnalysisRule",
    "AnalysisRuleCriteria",
    "AnalysisRuleCriteriaDict",
    "AnalysisRuleDict",
    "AnalyzedResource",
    "AnalyzedResourceDict",
    "AnalyzedResourceRequest",
    "AnalyzedResourceRequestDict",
    "AnalyzedResourceSummary",
    "AnalyzedResourceSummaryDict",
    "AnalyzerArchiveRuleRequest",
    "AnalyzerArchiveRuleRequestDict",
    "AnalyzerArchiveRuleRequestUpdateArchiveRule",
    "AnalyzerArchiveRuleRequestUpdateArchiveRuleDict",
    "AnalyzerConfiguration",
    "AnalyzerConfigurationDict",
    "AnalyzerFindingsStatisticsRequest",
    "AnalyzerFindingsStatisticsRequestDict",
    "AnalyzerRequest",
    "AnalyzerRequestDict",
    "AnalyzerSummary",
    "AnalyzerSummaryDict",
    "ArchiveRuleRequest",
    "ArchiveRuleRequestDict",
    "ArchiveRuleSummary",
    "ArchiveRuleSummaryDict",
    "CheckAccessNotGrantedResponse",
    "CheckAccessNotGrantedResponseDict",
    "CheckNoNewAccessResponse",
    "CheckNoNewAccessResponseDict",
    "CheckNoPublicAccessResponse",
    "CheckNoPublicAccessResponseDict",
    "CloudTrailDetails",
    "CloudTrailDetailsDict",
    "CloudTrailProperties",
    "CloudTrailPropertiesDict",
    "Configuration",
    "ConfigurationDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "CreateAccessPreviewResponse",
    "CreateAccessPreviewResponseDict",
    "CreateAnalyzerResponse",
    "CreateAnalyzerResponseDict",
    "CreateServiceLinkedAnalyzerResponse",
    "CreateServiceLinkedAnalyzerResponseDict",
    "Criterion",
    "CriterionDict",
    "DynamodbStreamConfiguration",
    "DynamodbStreamConfigurationDict",
    "DynamodbTableConfiguration",
    "DynamodbTableConfigurationDict",
    "EbsSnapshotConfiguration",
    "EbsSnapshotConfigurationDict",
    "EcrRepositoryConfiguration",
    "EcrRepositoryConfigurationDict",
    "EfsFileSystemConfiguration",
    "EfsFileSystemConfigurationDict",
    "ExternalAccessDetails",
    "ExternalAccessDetailsDict",
    "ExternalAccessFindingsStatistics",
    "ExternalAccessFindingsStatisticsDict",
    "Finding",
    "FindingAggregationAccountDetails",
    "FindingAggregationAccountDetailsDict",
    "FindingDetails",
    "FindingDetailsDict",
    "FindingDict",
    "FindingRequest",
    "FindingRequestDict",
    "FindingRequestUpdateFindings",
    "FindingRequestUpdateFindingsDict",
    "FindingSource",
    "FindingSourceDetail",
    "FindingSourceDetailDict",
    "FindingSourceDict",
    "FindingSummary",
    "FindingSummaryDict",
    "FindingSummaryV2",
    "FindingSummaryV2Dict",
    "FindingsStatistics",
    "FindingsStatisticsDict",
    "Findingv2Request",
    "Findingv2RequestDict",
    "GeneratedPolicy",
    "GeneratedPolicyDict",
    "GeneratedPolicyProperties",
    "GeneratedPolicyPropertiesDict",
    "GeneratedPolicyResult",
    "GeneratedPolicyResultDict",
    "GetAccessPreviewResponse",
    "GetAccessPreviewResponseDict",
    "GetAnalyzedResourceResponse",
    "GetAnalyzedResourceResponseDict",
    "GetAnalyzerResponse",
    "GetAnalyzerResponseDict",
    "GetArchiveRuleResponse",
    "GetArchiveRuleResponseDict",
    "GetFindingRecommendationResponse",
    "GetFindingRecommendationResponseDict",
    "GetFindingResponse",
    "GetFindingResponseDict",
    "GetFindingV2Response",
    "GetFindingV2ResponseDict",
    "GetFindingsStatisticsResponse",
    "GetFindingsStatisticsResponseDict",
    "GetGeneratedPolicyResponse",
    "GetGeneratedPolicyResponseDict",
    "IamRoleConfiguration",
    "IamRoleConfigurationDict",
    "InlineArchiveRule",
    "InlineArchiveRuleDict",
    "InternalAccessAnalysisRule",
    "InternalAccessAnalysisRuleCriteria",
    "InternalAccessAnalysisRuleCriteriaDict",
    "InternalAccessAnalysisRuleDict",
    "InternalAccessConfiguration",
    "InternalAccessConfigurationDict",
    "InternalAccessDetails",
    "InternalAccessDetailsDict",
    "InternalAccessFindingsStatistics",
    "InternalAccessFindingsStatisticsDict",
    "InternalAccessResourceTypeDetails",
    "InternalAccessResourceTypeDetailsDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "InvalidParameterException",
    "InvalidParameterExceptionDict",
    "InvalidParameterExceptionError",
    "InvalidParameterExceptionErrorDict",
    "JobDetails",
    "JobDetailsDict",
    "JobError",
    "JobErrorDict",
    "KmsGrantConfiguration",
    "KmsGrantConfigurationDict",
    "KmsGrantConstraints",
    "KmsGrantConstraintsDict",
    "KmsKeyConfiguration",
    "KmsKeyConfigurationDict",
    "ListAccessPreviewFindingsResponse",
    "ListAccessPreviewFindingsResponseDict",
    "ListAccessPreviewsResponse",
    "ListAccessPreviewsResponseDict",
    "ListAnalyzedResourcesResponse",
    "ListAnalyzedResourcesResponseDict",
    "ListAnalyzersResponse",
    "ListAnalyzersResponseDict",
    "ListArchiveRulesResponse",
    "ListArchiveRulesResponseDict",
    "ListFindingsResponse",
    "ListFindingsResponseDict",
    "ListFindingsV2Response",
    "ListFindingsV2ResponseDict",
    "ListPolicyGenerationsResponse",
    "ListPolicyGenerationsResponseDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "Location",
    "LocationDict",
    "NetworkOriginConfiguration",
    "NetworkOriginConfigurationDict",
    "PathElement",
    "PathElementDict",
    "PolicyCheckAccessNotGrantedRequest",
    "PolicyCheckAccessNotGrantedRequestDict",
    "PolicyCheckNoNewAccessRequest",
    "PolicyCheckNoNewAccessRequestDict",
    "PolicyCheckNoPublicAccessRequest",
    "PolicyCheckNoPublicAccessRequestDict",
    "PolicyGeneration",
    "PolicyGenerationDetails",
    "PolicyGenerationDetailsDict",
    "PolicyGenerationDict",
    "PolicyGenerationRequest",
    "PolicyGenerationRequestDict",
    "PolicyValidationRequest",
    "PolicyValidationRequestDict",
    "Position",
    "PositionDict",
    "RdsDbClusterSnapshotAttributeValue",
    "RdsDbClusterSnapshotAttributeValueDict",
    "RdsDbClusterSnapshotConfiguration",
    "RdsDbClusterSnapshotConfigurationDict",
    "RdsDbSnapshotAttributeValue",
    "RdsDbSnapshotAttributeValueDict",
    "RdsDbSnapshotConfiguration",
    "RdsDbSnapshotConfigurationDict",
    "ReasonSummary",
    "ReasonSummaryDict",
    "RecommendationError",
    "RecommendationErrorDict",
    "RecommendedStep",
    "RecommendedStepDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "ResourceScanRequest",
    "ResourceScanRequestDict",
    "ResourceTypeDetails",
    "ResourceTypeDetailsDict",
    "S3AccessPointConfiguration",
    "S3AccessPointConfigurationDict",
    "S3BucketAclGrantConfiguration",
    "S3BucketAclGrantConfigurationDict",
    "S3BucketConfiguration",
    "S3BucketConfigurationDict",
    "S3ExpressDirectoryAccessPointConfiguration",
    "S3ExpressDirectoryAccessPointConfigurationDict",
    "S3ExpressDirectoryBucketConfiguration",
    "S3ExpressDirectoryBucketConfigurationDict",
    "S3PublicAccessBlockConfiguration",
    "S3PublicAccessBlockConfigurationDict",
    "SecretsManagerSecretConfiguration",
    "SecretsManagerSecretConfigurationDict",
    "ServiceLinkedAnalyzerRequest",
    "ServiceLinkedAnalyzerRequestDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "SnsTopicConfiguration",
    "SnsTopicConfigurationDict",
    "SortCriteria",
    "SortCriteriaDict",
    "Span",
    "SpanDict",
    "SqsQueueConfiguration",
    "SqsQueueConfigurationDict",
    "StartPolicyGenerationResponse",
    "StartPolicyGenerationResponseDict",
    "StatusReason",
    "StatusReasonDict",
    "Substring",
    "SubstringDict",
    "TagsRequest",
    "TagsRequestDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "Trail",
    "TrailDict",
    "TrailProperties",
    "TrailPropertiesDict",
    "UnprocessableEntityException",
    "UnprocessableEntityExceptionDict",
    "UnprocessableEntityExceptionError",
    "UnprocessableEntityExceptionErrorDict",
    "UnusedAccessConfiguration",
    "UnusedAccessConfigurationDict",
    "UnusedAccessFindingsStatistics",
    "UnusedAccessFindingsStatisticsDict",
    "UnusedAccessTypeStatistics",
    "UnusedAccessTypeStatisticsDict",
    "UnusedAction",
    "UnusedActionDict",
    "UnusedIamRoleDetails",
    "UnusedIamRoleDetailsDict",
    "UnusedIamUserAccessKeyDetails",
    "UnusedIamUserAccessKeyDetailsDict",
    "UnusedIamUserPasswordDetails",
    "UnusedIamUserPasswordDetailsDict",
    "UnusedPermissionDetails",
    "UnusedPermissionDetailsDict",
    "UnusedPermissionsRecommendedStep",
    "UnusedPermissionsRecommendedStepDict",
    "UpdateAnalyzerResponse",
    "UpdateAnalyzerResponseDict",
    "ValidatePolicyFinding",
    "ValidatePolicyFindingDict",
    "ValidatePolicyResponse",
    "ValidatePolicyResponseDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "ValidationExceptionField",
    "ValidationExceptionFieldDict",
    "VpcConfiguration",
    "VpcConfigurationDict",
]
