from typing import Any, Optional



class BaseAppException(Exception):
    def __init__(
            self,
            message: str,
            sttaus_code: int = 400,
            details: [Optional[dict[str, Any]]] = None
    ):
        self.message = message
        self.status_code = sttaus_code
        self.details = details
        super().__init__(self.message)

class UserAlreadyExistsException(BaseAppException):
    def __init__(self, username: str):
        super().__init__(
            message=f"User with username '{username}' already exists", 
            status_code=409
        )

# Ошибки сервисов (Redis/DB)
class ServiceUnavailableException(BaseAppException):
    def __init__(self, service_name: str):
        super().__init__(
            message=f"Service '{service_name}' is currently unavailable", 
            status_code=503
        )

class NotFoundException(BaseAppException):
    def __init__(self, entity: str, entity_id: Any):
        super().__init__(
            message=f"{entity} with id {entity_id} not found", 
            status_code=404
        )