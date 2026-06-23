from uuid import UUID
from fastapi import APIRouter
from app.domain.models.dtos.create_acta_nacimiento_data_dto import CreateActaNacimientoDataDto
from app.domain.models.dtos.update_acta_nacimiento_data_dto import UpdateActaNacimientoDataDto
from app.domain.services.acta_nacimiento_data_service import ActaNacimientoDataService

router = APIRouter(
    prefix="/acta-nacimiento-data",
    tags=["Acta Nacimiento Data"]
)

@router.post("/create")
async def create_acta_nacimiento_data(request: CreateActaNacimientoDataDto):
    return await ActaNacimientoDataService.create_acta_nacimiento_data(
        document_id=request.document_id,
        nombre_completo=request.nombre_completo,
        fecha_nacimiento=request.fecha_nacimiento,
        lugar_nacimiento=request.lugar_nacimiento,
        sexo=request.sexo,
        nombre_padre=request.nombre_padre,
        nombre_madre=request.nombre_madre,
        numero_acta=request.numero_acta,
        libro=request.libro,
        oficialia=request.oficialia,
        municipio_registro=request.municipio_registro,
        entidad_registro=request.entidad_registro,
        fecha_registro=request.fecha_registro
    )

@router.get("/all")
async def get_all_acta_nacimiento_data():
    return await ActaNacimientoDataService.get_all_acta_nacimiento_data()

@router.get("/{acta_nacimiento_data_id}")
async def get_acta_nacimiento_data_by_id(acta_nacimiento_data_id: UUID):
    return await ActaNacimientoDataService.get_acta_nacimiento_data_by_id(acta_nacimiento_data_id)

@router.put("/{acta_nacimiento_data_id}")
async def update_acta_nacimiento_data(acta_nacimiento_data_id: UUID, request: UpdateActaNacimientoDataDto):
    return await ActaNacimientoDataService.update_acta_nacimiento_data(
        acta_nacimiento_data_id=acta_nacimiento_data_id,
        nombre_completo=request.nombre_completo,
        fecha_nacimiento=request.fecha_nacimiento,
        lugar_nacimiento=request.lugar_nacimiento,
        sexo=request.sexo,
        nombre_padre=request.nombre_padre,
        nombre_madre=request.nombre_madre,
        numero_acta=request.numero_acta,
        libro=request.libro,
        oficialia=request.oficialia,
        municipio_registro=request.municipio_registro,
        entidad_registro=request.entidad_registro,
        fecha_registro=request.fecha_registro
    )

@router.delete("/{acta_nacimiento_data_id}")
async def delete_acta_nacimiento_data(acta_nacimiento_data_id: UUID):
    return await ActaNacimientoDataService.delete_acta_nacimiento_data(acta_nacimiento_data_id)
