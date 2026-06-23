from uuid import UUID
from fastapi import APIRouter
from app.domain.models.dtos.create_curp_data_dto import CreateCurpDataDto
from app.domain.models.dtos.update_curp_data_dto import UpdateCurpDataDto
from app.domain.services.curp_data_service import CurpDataService

router = APIRouter(
    prefix="/curp-data",
    tags=["CURP Data"]
)

@router.post("/create")
async def create_curp_data(request: CreateCurpDataDto):
    return await CurpDataService.create_curp_data(
        document_id=request.document_id,
        curp=request.curp,
        nombres=request.nombres,
        apellido_paterno=request.apellido_paterno,
        apellido_materno=request.apellido_materno,
        sexo=request.sexo,
        fecha_nacimiento=request.fecha_nacimiento,
        entidad_nacimiento=request.entidad_nacimiento,
        nacionalidad=request.nacionalidad
    )

@router.get("/all")
async def get_all_curp_data():
    return await CurpDataService.get_all_curp_data()

@router.get("/{curp_data_id}")
async def get_curp_data_by_id(curp_data_id: UUID):
    return await CurpDataService.get_curp_data_by_id(curp_data_id)

@router.put("/{curp_data_id}")
async def update_curp_data(curp_data_id: UUID, request: UpdateCurpDataDto):
    return await CurpDataService.update_curp_data(
        curp_data_id=curp_data_id,
        curp=request.curp,
        nombres=request.nombres,
        apellido_paterno=request.apellido_paterno,
        apellido_materno=request.apellido_materno,
        sexo=request.sexo,
        fecha_nacimiento=request.fecha_nacimiento,
        entidad_nacimiento=request.entidad_nacimiento,
        nacionalidad=request.nacionalidad
    )

@router.delete("/{curp_data_id}")
async def delete_curp_data(curp_data_id: UUID):
    return await CurpDataService.delete_curp_data(curp_data_id)
