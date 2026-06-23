from fastapi import HTTPException

from app.infrastructure.database.repositories.document_type_repository import DocumentTypeRepository


class DocumentTypeService:

    @staticmethod
    async def create_document_type(code: str, name: str, description: str | None = None):
        existing_document_type = await DocumentTypeRepository.get_by_code(code)

        if existing_document_type:
            raise HTTPException(
                status_code=400,
                detail="Document type code already exists"
            )

        return await DocumentTypeRepository.create_document_type(
            code=code,
            name=name,
            description=description
        )

    @staticmethod
    async def get_all_document_types():
        return await DocumentTypeRepository.get_all_document_types()

    @staticmethod
    async def get_document_type_by_id(document_type_id: int):
        document_type = await DocumentTypeRepository.get_by_id(document_type_id)

        if document_type is None:
            raise HTTPException(status_code=404, detail="Document type not found")

        return document_type

    @staticmethod
    async def update_document_type(document_type_id: int, code: str | None = None, name: str | None = None,
                                   description: str | None = None):
        document_type = await DocumentTypeRepository.get_by_id(document_type_id)

        if document_type is None:
            raise HTTPException(status_code=404, detail="Document type not found")

        if code is not None:
            existing_document_type = await DocumentTypeRepository.get_by_code(code)

            if existing_document_type and existing_document_type.id != document_type_id:
                raise HTTPException(
                    status_code=400,
                    detail="Document type code already exists"
                )

        return await DocumentTypeRepository.update_document_type(
            document_type_id=document_type_id,
            code=code,
            name=name,
            description=description
        )

    @staticmethod
    async def delete_document_type(document_type_id: int):
        document_type = await DocumentTypeRepository.get_by_id(document_type_id)

        if document_type is None:
            raise HTTPException(status_code=404, detail="Document type not found")

        return await DocumentTypeRepository.delete_document_type(document_type_id)
