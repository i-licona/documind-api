from fastapi import HTTPException
from app.infrastructure.database.repositories.curp_data_repository import CurpDataRepository


class CurpDataService:

    @staticmethod
    async def create_curp_data(
        document_id,
        curp=None,
        nombres=None,
        apellido_paterno=None,
        apellido_materno=None,
        sexo=None,
        fecha_nacimiento=None,
        entidad_nacimiento=None,
        nacionalidad=None
    ):
        existing = await CurpDataRepository.get_by_document_id(document_id)
        if existing:
            raise HTTPException(status_code=400, detail="CURP data for this document already exists")

        return await CurpDataRepository.create_curp_data(
            document_id=document_id,
            curp=curp,
            nombres=nombres,
            apellido_paterno=apellido_paterno,
            apellido_materno=apellido_materno,
            sexo=sexo,
            fecha_nacimiento=fecha_nacimiento,
            entidad_nacimiento=entidad_nacimiento,
            nacionalidad=nacionalidad
        )

    @staticmethod
    async def get_all_curp_data():
        return await CurpDataRepository.get_all_curp_data()

    @staticmethod
    async def get_curp_data_by_id(curp_data_id):
        record = await CurpDataRepository.get_by_id(curp_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="CURP data not found")
        return record

    @staticmethod
    async def update_curp_data(
        curp_data_id,
        curp=None,
        nombres=None,
        apellido_paterno=None,
        apellido_materno=None,
        sexo=None,
        fecha_nacimiento=None,
        entidad_nacimiento=None,
        nacionalidad=None
    ):
        record = await CurpDataRepository.update_curp_data(
            curp_data_id=curp_data_id,
            curp=curp,
            nombres=nombres,
            apellido_paterno=apellido_paterno,
            apellido_materno=apellido_materno,
            sexo=sexo,
            fecha_nacimiento=fecha_nacimiento,
            entidad_nacimiento=entidad_nacimiento,
            nacionalidad=nacionalidad
        )

        if record is None:
            raise HTTPException(status_code=404, detail="CURP data not found")
        return record

    @staticmethod
    async def delete_curp_data(curp_data_id):
        record = await CurpDataRepository.get_by_id(curp_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="CURP data not found")
        return await CurpDataRepository.delete_curp_data(curp_data_id)
