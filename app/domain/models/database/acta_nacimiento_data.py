import uuid

from sqlalchemy import Column, DateTime, func
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.dialects.postgresql import UUID

from app.infrastructure.database.database import Base


class ActaNacimientoData(Base):

    __tablename__ = "acta_nacimiento_data"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    document_id = Column(
        UUID(as_uuid=True),
        ForeignKey("documents.id"),
        nullable=False,
        unique=True
    )

    nombre_completo = Column(String(300))

    fecha_nacimiento = Column(Date)

    lugar_nacimiento = Column(String(300))

    sexo = Column(String(20))

    nombre_padre = Column(String(300))

    nombre_madre = Column(String(300))

    numero_acta = Column(String(100))

    libro = Column(String(50))

    oficialia = Column(String(50))

    municipio_registro = Column(String(200))

    entidad_registro = Column(String(200))

    fecha_registro = Column(Date)
    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )