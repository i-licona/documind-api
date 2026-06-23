from uuid import UUID
from datetime import date
from typing import Optional
from pydantic import BaseModel


class CreateIneDataDto(BaseModel):
    document_id: UUID
    nombre: Optional[str] = None
    apellido_paterno: Optional[str] = None
    apellido_materno: Optional[str] = None
    curp: Optional[str] = None
    sexo: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    clave_elector: Optional[str] = None
    vigencia: Optional[str] = None
    domicilio: Optional[str] = None
    codigo_postal: Optional[str] = None
    entidad: Optional[str] = None
    municipio: Optional[str] = None
