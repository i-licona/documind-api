from fastapi import HTTPException
from app.infrastructure.database.repositories.acta_nacimiento_data_repository import ActaNacimientoDataRepository


class ActaNacimientoDataService:

    @staticmethod
    async def create_acta_nacimiento_data(
        document_id,
        nombre_completo=None,
        fecha_nacimiento=None,
        lugar_nacimiento=None,
        sexo=None,
        nombre_padre=None,
        nombre_madre=None,
        numero_acta=None,
        libro=None,
        oficialia=None,
        municipio_registro=None,
        entidad_registro=None,
        fecha_registro=None
    ):
        existing = await ActaNacimientoDataRepository.get_by_document_id(document_id)
        if existing:
            raise HTTPException(status_code=400, detail="Acta de nacimiento data for this document already exists")

        return await ActaNacimientoDataRepository.create_acta_nacimiento_data(
            document_id=document_id,
            nombre_completo=nombre_completo,
            fecha_nacimiento=fecha_nacimiento,
            lugar_nacimiento=lugar_nacimiento,
            sexo=sexo,
            nombre_padre=nombre_padre,
            nombre_madre=nombre_madre,
            numero_acta=numero_acta,
            libro=libro,
            oficialia=oficialia,
            municipio_registro=municipio_registro,
            entidad_registro=entidad_registro,
            fecha_registro=fecha_registro
        )

    @staticmethod
    async def get_all_acta_nacimiento_data():
        return await ActaNacimientoDataRepository.get_all_acta_nacimiento_data()

    @staticmethod
    async def get_acta_nacimiento_data_by_id(acta_nacimiento_data_id):
        record = await ActaNacimientoDataRepository.get_by_id(acta_nacimiento_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="Acta de nacimiento data not found")
        return record

    @staticmethod
    async def update_acta_nacimiento_data(
        acta_nacimiento_data_id,
        nombre_completo=None,
        fecha_nacimiento=None,
        lugar_nacimiento=None,
        sexo=None,
        nombre_padre=None,
        nombre_madre=None,
        numero_acta=None,
        libro=None,
        oficialia=None,
        municipio_registro=None,
        entidad_registro=None,
        fecha_registro=None
    ):
        record = await ActaNacimientoDataRepository.update_acta_nacimiento_data(
            acta_nacimiento_data_id=acta_nacimiento_data_id,
            nombre_completo=nombre_completo,
            fecha_nacimiento=fecha_nacimiento,
            lugar_nacimiento=lugar_nacimiento,
            sexo=sexo,
            nombre_padre=nombre_padre,
            nombre_madre=nombre_madre,
            numero_acta=numero_acta,
            libro=libro,
            oficialia=oficialia,
            municipio_registro=municipio_registro,
            entidad_registro=entidad_registro,
            fecha_registro=fecha_registro
        )

        if record is None:
            raise HTTPException(status_code=404, detail="Acta de nacimiento data not found")
        return record

    @staticmethod
    async def delete_acta_nacimiento_data(acta_nacimiento_data_id):
        record = await ActaNacimientoDataRepository.get_by_id(acta_nacimiento_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="Acta de nacimiento data not found")
        return await ActaNacimientoDataRepository.delete_acta_nacimiento_data(acta_nacimiento_data_id)
