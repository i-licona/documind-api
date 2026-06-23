from uuid import UUID
from datetime import date
from typing import Optional
from pydantic import BaseModel


class CreateCurpDataDto(BaseModel):
    document_id: UUID
    curp: Optional[str] = None
    nombres: Optional[str] = None
    apellido_paterno: Optional[str] = None
    apellido_materno: Optional[str] = None
    sexo: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    entidad_nacimiento: Optional[str] = None
    nacionalidad: Optional[str] = None
