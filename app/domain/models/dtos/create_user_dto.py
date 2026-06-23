from pydantic import BaseModel
from pydantic import EmailStr


class CreateUserDto(BaseModel):
    email: EmailStr
    password: str
    full_name: str