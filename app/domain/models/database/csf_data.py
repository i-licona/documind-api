import uuid

from sqlalchemy import Column, DateTime, func
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.dialects.postgresql import UUID

from app.infrastructure.database.database import Base


class CsfData(Base):

    __tablename__ = "csf_data"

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

    rfc = Column(String(13))

    curp = Column(String(18))

    nombre_o_razon_social = Column(String(300))

    regimen_fiscal = Column(String(300))

    codigo_postal = Column(String(10))

    fecha_inicio_operaciones = Column(Date)

    estatus_padron = Column(String(100))
    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )