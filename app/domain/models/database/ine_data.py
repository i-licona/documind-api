import uuid

from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.dialects.postgresql import UUID

from app.infrastructure.database.database import Base


class IneData(Base):

    __tablename__ = "ine_data"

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

    nombre = Column(String(200))

    apellido_paterno = Column(String(100))

    apellido_materno = Column(String(100))

    curp = Column(String(18))

    sexo = Column(String(20))

    fecha_nacimiento = Column(Date)

    clave_elector = Column(String(30))

    vigencia = Column(String(20))

    domicilio = Column(Text)

    codigo_postal = Column(String(10))

    entidad = Column(String(100))

    municipio = Column(String(100))