from app.infrastructure.database.database import SessionLocal
from app.domain.models.database.document_type import DocumentType


class DocumentTypeRepository:

    @staticmethod
    async def create_document_type(code, name, description=None):
        db = SessionLocal()

        document_type = DocumentType(
            code=code,
            name=name,
            description=description
        )

        db.add(document_type)
        db.commit()
        db.refresh(document_type)
        db.close()

        return document_type

    @staticmethod
    async def get_all_document_types():
        db = SessionLocal()
        document_types = db.query(DocumentType).all()
        db.close()
        return document_types

    @staticmethod
    async def get_by_id(document_type_id):
        db = SessionLocal()
        document_type = db.query(DocumentType).filter(
            DocumentType.id == document_type_id
        ).first()
        db.close()
        return document_type

    @staticmethod
    async def get_by_code(document_code):
        db = SessionLocal()
        document_type = db.query(DocumentType).filter(
            DocumentType.code == document_code
        ).first()
        db.close()
        return document_type

    @staticmethod
    async def update_document_type(document_type_id, code=None, name=None, description=None):
        db = SessionLocal()
        document_type = db.query(DocumentType).filter(
            DocumentType.id == document_type_id
        ).first()

        if document_type is None:
            db.close()
            return None

        if code is not None:
            document_type.code = code
        if name is not None:
            document_type.name = name
        if description is not None:
            document_type.description = description

        db.commit()
        db.refresh(document_type)
        db.close()

        return document_type

    @staticmethod
    async def delete_document_type(document_type_id):
        db = SessionLocal()
        document_type = db.query(DocumentType).filter(
            DocumentType.id == document_type_id
        ).first()

        if document_type is None:
            db.close()
            return None

        db.delete(document_type)
        db.commit()
        db.close()

        return True