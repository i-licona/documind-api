from typing import Optional

from pydantic import BaseModel


class UpdateUserDto(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None
    full_name: Optional[str] = None
