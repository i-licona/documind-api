from uuid import UUID
from fastapi import APIRouter
from app.domain.models.dtos.create_csf_data_dto import CreateCsfDataDto
from app.domain.models.dtos.update_csf_data_dto import UpdateCsfDataDto
from app.domain.services.csf_data_service import CsfDataService

router = APIRouter(
    prefix="/csf-data",
    tags=["CSF Data"]
)

@router.post("/create")
async def create_csf_data(request: CreateCsfDataDto):
    return await CsfDataService.create_csf_data(
        document_id=request.document_id,
        rfc=request.rfc,
        curp=request.curp,
        nombre_o_razon_social=request.nombre_o_razon_social,
        regimen_fiscal=request.regimen_fiscal,
        codigo_postal=request.codigo_postal,
        fecha_inicio_operaciones=request.fecha_inicio_operaciones,
        estatus_padron=request.estatus_padron
    )

@router.get("/all")
async def get_all_csf_data():
    return await CsfDataService.get_all_csf_data()

@router.get("/{csf_data_id}")
async def get_csf_data_by_id(csf_data_id: UUID):
    return await CsfDataService.get_csf_data_by_id(csf_data_id)

@router.put("/{csf_data_id}")
async def update_csf_data(csf_data_id: UUID, request: UpdateCsfDataDto):
    return await CsfDataService.update_csf_data(
        csf_data_id=csf_data_id,
        rfc=request.rfc,
        curp=request.curp,
        nombre_o_razon_social=request.nombre_o_razon_social,
        regimen_fiscal=request.regimen_fiscal,
        codigo_postal=request.codigo_postal,
        fecha_inicio_operaciones=request.fecha_inicio_operaciones,
        estatus_padron=request.estatus_padron
    )

@router.delete("/{csf_data_id}")
async def delete_csf_data(csf_data_id: UUID):
    return await CsfDataService.delete_csf_data(csf_data_id)
