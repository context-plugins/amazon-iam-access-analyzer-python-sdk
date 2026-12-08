from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.throttling_exception import ThrottlingException
from ..models.unprocessable_entity_exception import UnprocessableEntityException

CheckAccessNotGrantedErrorBody: TypeAlias = (
    InvalidParameterException
    | AccessDeniedException
    | UnprocessableEntityException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CheckAccessNotGrantedError:
    def map(self, status_code: int, content: bytes) -> CheckAccessNotGrantedErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 422:
                return decode_json[UnprocessableEntityException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


check_access_not_granted_error_mapper: Final[
    ErrorMapper[CheckAccessNotGrantedErrorBody]
] = _CheckAccessNotGrantedError()
