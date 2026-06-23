from fastapi import HTTPException
from app.infrastructure.database.repositories.ine_data_repository import IneDataRepository


class IneDataService:

    @staticmethod
    async def create_ine_data(
        document_id,
        nombre=None,
        apellido_paterno=None,
        apellido_materno=None,
        curp=None,
        sexo=None,
        fecha_nacimiento=None,
        clave_elector=None,
        vigencia=None,
        domicilio=None,
        codigo_postal=None,
        entidad=None,
        municipio=None
    ):
        existing = await IneDataRepository.get_by_document_id(document_id)
        if existing:
            raise HTTPException(status_code=400, detail="INE data for this document already exists")

        return await IneDataRepository.create_ine_data(
            document_id=document_id,
            nombre=nombre,
            apellido_paterno=apellido_paterno,
            apellido_materno=apellido_materno,
            curp=curp,
            sexo=sexo,
            fecha_nacimiento=fecha_nacimiento,
            clave_elector=clave_elector,
            vigencia=vigencia,
            domicilio=domicilio,
            codigo_postal=codigo_postal,
            entidad=entidad,
            municipio=municipio
        )

    @staticmethod
    async def get_all_ine_data():
        return await IneDataRepository.get_all_ine_data()

    @staticmethod
    async def get_ine_data_by_id(ine_data_id):
        record = await IneDataRepository.get_by_id(ine_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="INE data not found")
        return record

    @staticmethod
    async def update_ine_data(
        ine_data_id,
        nombre=None,
        apellido_paterno=None,
        apellido_materno=None,
        curp=None,
        sexo=None,
        fecha_nacimiento=None,
        clave_elector=None,
        vigencia=None,
        domicilio=None,
        codigo_postal=None,
        entidad=None,
        municipio=None
    ):
        record = await IneDataRepository.update_ine_data(
            ine_data_id=ine_data_id,
            nombre=nombre,
            apellido_paterno=apellido_paterno,
            apellido_materno=apellido_materno,
            curp=curp,
            sexo=sexo,
            fecha_nacimiento=fecha_nacimiento,
            clave_elector=clave_elector,
            vigencia=vigencia,
            domicilio=domicilio,
            codigo_postal=codigo_postal,
            entidad=entidad,
            municipio=municipio
        )

        if record is None:
            raise HTTPException(status_code=404, detail="INE data not found")
        return record

    @staticmethod
    async def delete_ine_data(ine_data_id):
        record = await IneDataRepository.get_by_id(ine_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="INE data not found")
        return await IneDataRepository.delete_ine_data(ine_data_id)
