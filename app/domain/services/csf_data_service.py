from fastapi import HTTPException
from app.infrastructure.database.repositories.csf_data_repository import CsfDataRepository


class CsfDataService:

    @staticmethod
    async def create_csf_data(
        document_id,
        rfc=None,
        curp=None,
        nombre_o_razon_social=None,
        regimen_fiscal=None,
        codigo_postal=None,
        fecha_inicio_operaciones=None,
        estatus_padron=None
    ):
        existing = await CsfDataRepository.get_by_document_id(document_id)
        if existing:
            raise HTTPException(status_code=400, detail="CSF data for this document already exists")

        return await CsfDataRepository.create_csf_data(
            document_id=document_id,
            rfc=rfc,
            curp=curp,
            nombre_o_razon_social=nombre_o_razon_social,
            regimen_fiscal=regimen_fiscal,
            codigo_postal=codigo_postal,
            fecha_inicio_operaciones=fecha_inicio_operaciones,
            estatus_padron=estatus_padron
        )

    @staticmethod
    async def get_all_csf_data():
        return await CsfDataRepository.get_all_csf_data()

    @staticmethod
    async def get_csf_data_by_id(csf_data_id):
        record = await CsfDataRepository.get_by_id(csf_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="CSF data not found")
        return record

    @staticmethod
    async def update_csf_data(
        csf_data_id,
        rfc=None,
        curp=None,
        nombre_o_razon_social=None,
        regimen_fiscal=None,
        codigo_postal=None,
        fecha_inicio_operaciones=None,
        estatus_padron=None
    ):
        record = await CsfDataRepository.update_csf_data(
            csf_data_id=csf_data_id,
            rfc=rfc,
            curp=curp,
            nombre_o_razon_social=nombre_o_razon_social,
            regimen_fiscal=regimen_fiscal,
            codigo_postal=codigo_postal,
            fecha_inicio_operaciones=fecha_inicio_operaciones,
            estatus_padron=estatus_padron
        )

        if record is None:
            raise HTTPException(status_code=404, detail="CSF data not found")
        return record

    @staticmethod
    async def delete_csf_data(csf_data_id):
        record = await CsfDataRepository.get_by_id(csf_data_id)
        if record is None:
            raise HTTPException(status_code=404, detail="CSF data not found")
        return await CsfDataRepository.delete_csf_data(csf_data_id)
