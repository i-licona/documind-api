from uuid import UUID
from typing import Optional
from pydantic import BaseModel, EmailStr


class CreateCustomerDto(BaseModel):
    created_by: UUID
    full_name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    status: Optional[str] = "ACTIVE"
