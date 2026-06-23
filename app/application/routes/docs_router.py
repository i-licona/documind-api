from fastapi import APIRouter, Form, UploadFile, Depends
from app.domain.services.chunk_service import ChunkService
from app.domain.services.document_service import DocumentService
from app.shared.security.auth_dependency import get_current_user

router = APIRouter(
    prefix="/docs",
    tags=["Documents"]
)

@router.post("/upload/init")
async def init_upload(urrent_user = Depends(get_current_user)):
    upload_id = await ChunkService.init_upload()
    return {"upload_id": upload_id}

@router.post("/upload/chunk")
async def upload_chunk(
    upload_id: str = Form(...), 
    chunk_number: int = Form(...), 
    chunk: UploadFile = Form(...)
):
    
    await ChunkService.save_chunk(upload_id, chunk_number, chunk)
    return {"upload_id": upload_id}

@router.post("/upload/complete")
async def complete_upload(
    upload_id: str = Form(...), 
    customer_id: str = Form(...),   
    filename: str = Form(...),
    document_code: str = Form(...),
    current_user = Depends(get_current_user)
):
    result = await ChunkService.complete_upload(upload_id, filename, document_code, current_user.id, customer_id)
    return result

@router.get("/list")
async def list_documents(current_user = Depends(get_current_user)):
    documents = await DocumentService.get_all_documents()
    return documents