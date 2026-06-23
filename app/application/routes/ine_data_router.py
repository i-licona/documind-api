from uuid import UUID
from fastapi import APIRouter
from app.domain.models.dtos.create_ine_data_dto import CreateIneDataDto
from app.domain.models.dtos.update_ine_data_dto import UpdateIneDataDto
from app.domain.services.ine_data_service import IneDataService

router = APIRouter(
    prefix="/ine-data",
    tags=["INE Data"]
)

@router.post("/create")
async def create_ine_data(request: CreateIneDataDto):
    return await IneDataService.create_ine_data(
        document_id=request.document_id,
        nombre=request.nombre,
        apellido_paterno=request.apellido_paterno,
        apellido_materno=request.apellido_materno,
        curp=request.curp,
        sexo=request.sexo,
        fecha_nacimiento=request.fecha_nacimiento,
        clave_elector=request.clave_elector,
        vigencia=request.vigencia,
        domicilio=request.domicilio,
        codigo_postal=request.codigo_postal,
        entidad=request.entidad,
        municipio=request.municipio
    )

@router.get("/all")
async def get_all_ine_data():
    return await IneDataService.get_all_ine_data()

@router.get("/{ine_data_id}")
async def get_ine_data_by_id(ine_data_id: UUID):
    return await IneDataService.get_ine_data_by_id(ine_data_id)

@router.put("/{ine_data_id}")
async def update_ine_data(ine_data_id: UUID, request: UpdateIneDataDto):
    return await IneDataService.update_ine_data(
        ine_data_id=ine_data_id,
        nombre=request.nombre,
        apellido_paterno=request.apellido_paterno,
        apellido_materno=request.apellido_materno,
        curp=request.curp,
        sexo=request.sexo,
        fecha_nacimiento=request.fecha_nacimiento,
        clave_elector=request.clave_elector,
        vigencia=request.vigencia,
        domicilio=request.domicilio,
        codigo_postal=request.codigo_postal,
        entidad=request.entidad,
        municipio=request.municipio
    )

@router.delete("/{ine_data_id}")
async def delete_ine_data(ine_data_id: UUID):
    return await IneDataService.delete_ine_data(ine_data_id)
