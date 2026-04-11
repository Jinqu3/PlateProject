from datetime import date
from fastapi import HTTPException

# === Базовые исключения ===
class BaseAppException(Exception):
    detail = "Непредвиденная ошибка"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


class BaseAppHTTPException(HTTPException):
    def __init__(self, status_code: int = 500, detail: str = None):
        super().__init__(status_code=status_code, detail=detail)


# === Объект не найден===
class ObjectNotFoundException(BaseAppException):
    detail = "Объект не найден"

class UserNotFoundException(BaseAppException):

    detail = "Пользователь не найден"



class UserNotFoundHTTPException(BaseAppHTTPException):
    def __init__(self):
        super().__init__(
            status_code=404,
            detail=f"Пользователь не найден"
        )


# === Бизнес-логика: обычные исключения ===

class IncorrectPasswordException(BaseAppException):

    detail = "Неверный пароль"


class ObjectAlreadyExistsException(BaseAppException):
    detail = "Объект уже создан"

class UserAlreadyExistsException(ObjectAlreadyExistsException):

    detail = "Пользователь уже существует"


# === HTTP-исключения: ===

class IncorrectPasswordHTTPException(BaseAppHTTPException):

    def __init__(self):
        super().__init__(
            status_code=409,
            detail="Неверный пароль"
        )

class UserAlreadyExistsHTTPException(BaseAppHTTPException):
    def __init__(self, email: str):
        super().__init__(
            status_code=409,
            detail=f"Пользователь c email {email} уже существует"
        )

