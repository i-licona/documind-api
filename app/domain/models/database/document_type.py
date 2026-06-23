from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.infrastructure.database.database import Base


class DocumentType(Base):

    __tablename__ = "document_types"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    code = Column(
        String,
        unique=True,
        nullable=False
    )

    name = Column(
        String,
        nullable=False
    )

    description = Column(String)