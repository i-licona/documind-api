from app.infrastructure.database.database import SessionLocal

from app.domain.models.database.document import Document


class DocumentRepository:

    @staticmethod
    async def create_document(
        user_id,
        customer_id,
        document_type_id,
        filename,
        bucket,
        object_key
    ):

        db = SessionLocal()

        document = Document(
            user_id=user_id,
            customer_id=customer_id,
            document_type_id=document_type_id,
            filename=filename,
            bucket=bucket,
            object_key=object_key,
            status="UPLOADED"
        )

        db.add(document)
        db.commit()
        db.refresh(document)
        db.close()

        return document

    @staticmethod
    def get_document_by_id(document_id):
        db = SessionLocal()
        document = db.query(Document).filter(
            Document.id == document_id
        ).first()
        db.close()
        return document
    
    @staticmethod
    def get_all_documents():
        db = SessionLocal()
        documents = db.query(Document).all()
        db.close()
        return documents

    @staticmethod
    def get_documents_by_customer_id(customer_id):
        db = SessionLocal()
        documents = db.query(Document).filter(Document.customer_id == customer_id).all()
        db.close()
        return documents
    
