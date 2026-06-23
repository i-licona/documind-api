import uuid

from sqlalchemy import Column, DateTime, func
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.dialects.postgresql import UUID

from app.infrastructure.database.database import Base


class CurpData(Base):

    __tablename__ = "curp_data"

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

    curp = Column(String(18))

    nombres = Column(String(200))

    apellido_paterno = Column(String(100))

    apellido_materno = Column(String(100))

    sexo = Column(String(20))

    fecha_nacimiento = Column(Date)

    entidad_nacimiento = Column(String(100))

    nacionalidad = Column(String(50))
    
    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )