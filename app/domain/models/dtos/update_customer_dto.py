from uuid import UUID
from typing import Optional
from pydantic import BaseModel, EmailStr


class UpdateCustomerDto(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    status: Optional[str] = None
