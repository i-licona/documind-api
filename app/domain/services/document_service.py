from app.infrastructure.database.repositories.document_repository import DocumentRepository

class DocumentService:

    @staticmethod
    async def get_document_by_id(document_id):
        document = DocumentRepository.get_document_by_id(document_id)
        return document
    
    @staticmethod
    async def get_all_documents():
        documents = DocumentRepository.get_all_documents()
        return documents