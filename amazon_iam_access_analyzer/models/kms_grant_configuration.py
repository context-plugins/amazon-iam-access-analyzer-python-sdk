from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_grant_constraints import KmsGrantConstraints, KmsGrantConstraintsDict


class KmsGrantConfiguration(SdkBaseModel):
    operations: list[str]
    """A list of operations that the grant permits."""

    grantee_principal: str = Field(alias="granteePrincipal")
    """The principal that is given permission to perform the operations that the grant permits."""

    retiring_principal: Optional[str] = Field(default=UNSET, alias="retiringPrincipal")
    """The principal that is given permission to retire the grant by using RetireGrant operation."""

    constraints: Optional[KmsGrantConstraints] = UNSET
    issuing_account: str = Field(alias="issuingAccount")
    """The Amazon Web Services account under which the grant was issued. The account is used to propose KMS grants
    issued by accounts other than the owner of the key."""


class KmsGrantConfigurationDict(TypedDict):
    operations: list[str]
    grantee_principal: str
    retiring_principal: NotRequired[str]
    constraints: NotRequired[KmsGrantConstraintsDict]
    issuing_account: str
