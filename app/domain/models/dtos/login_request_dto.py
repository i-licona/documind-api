from pydantic import EmailStr
from pydantic import BaseModel


class LoginRequest(BaseModel):
    email: EmailStr
    password: str