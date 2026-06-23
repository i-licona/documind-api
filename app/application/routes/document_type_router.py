from fastapi import APIRouter

from app.domain.models.dtos.create_document_type_dto import CreateDocumentTypeDto
from app.domain.models.dtos.update_document_type_dto import UpdateDocumentTypeDto
from app.domain.services.document_type_service import DocumentTypeService

router = APIRouter(
    prefix="/document-types",
    tags=["Document Types"]
)


@router.post("/create")
async def create_document_type(request: CreateDocumentTypeDto):
    return await DocumentTypeService.create_document_type(
        code=request.code,
        name=request.name,
        description=request.description
    )


@router.get("/all")
async def get_all_document_types():
    return await DocumentTypeService.get_all_document_types()


@router.get("/{document_type_id}")
async def get_document_type_by_id(document_type_id: int):
    return await DocumentTypeService.get_document_type_by_id(document_type_id)


@router.put("/{document_type_id}")
async def update_document_type(document_type_id: int, request: UpdateDocumentTypeDto):
    return await DocumentTypeService.update_document_type(
        document_type_id=document_type_id,
        code=request.code,
        name=request.name,
        description=request.description
    )


@router.delete("/{document_type_id}")
async def delete_document_type(document_type_id: int):
    return await DocumentTypeService.delete_document_type(document_type_id)
