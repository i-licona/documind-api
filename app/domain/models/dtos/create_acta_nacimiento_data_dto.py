from uuid import UUID
from datetime import date
from typing import Optional
from pydantic import BaseModel


class CreateActaNacimientoDataDto(BaseModel):
    document_id: UUID
    nombre_completo: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    lugar_nacimiento: Optional[str] = None
    sexo: Optional[str] = None
    nombre_padre: Optional[str] = None
    nombre_madre: Optional[str] = None
    numero_acta: Optional[str] = None
    libro: Optional[str] = None
    oficialia: Optional[str] = None
    municipio_registro: Optional[str] = None
    entidad_registro: Optional[str] = None
    fecha_registro: Optional[date] = None
