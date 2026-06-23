from uuid import UUID
from datetime import date
from typing import Optional
from pydantic import BaseModel


class CreateCsfDataDto(BaseModel):
    document_id: UUID
    rfc: Optional[str] = None
    curp: Optional[str] = None
    nombre_o_razon_social: Optional[str] = None
    regimen_fiscal: Optional[str] = None
    codigo_postal: Optional[str] = None
    fecha_inicio_operaciones: Optional[date] = None
    estatus_padron: Optional[str] = None
