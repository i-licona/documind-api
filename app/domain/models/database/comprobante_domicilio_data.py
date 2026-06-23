import uuid

from sqlalchemy import Column, DateTime, func
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.dialects.postgresql import UUID

from app.infrastructure.database.database import Base


class ComprobanteDomicilioData(Base):

    __tablename__ = "comprobante_domicilio_data"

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

    nombre_titular = Column(String(300))

    calle = Column(String(300))

    numero_exterior = Column(String(50))

    numero_interior = Column(String(50))

    colonia = Column(String(200))

    municipio = Column(String(200))

    estado = Column(String(200))

    codigo_postal = Column(String(10))

    fecha_emision = Column(Date)

    compania_emisora = Column(String(200))

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )