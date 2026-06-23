from app.infrastructure.database.database import SessionLocal
from app.domain.models.database.csf_data import CsfData


class CsfDataRepository:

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
        db = SessionLocal()

        record = CsfData(
            document_id=document_id,
            rfc=rfc,
            curp=curp,
            nombre_o_razon_social=nombre_o_razon_social,
            regimen_fiscal=regimen_fiscal,
            codigo_postal=codigo_postal,
            fecha_inicio_operaciones=fecha_inicio_operaciones,
            estatus_padron=estatus_padron
        )

        db.add(record)
        db.commit()
        db.refresh(record)
        db.close()

        return record

    @staticmethod
    async def get_all_csf_data():
        db = SessionLocal()
        records = db.query(CsfData).all()
        db.close()
        return records

    @staticmethod
    async def get_by_id(csf_data_id):
        db = SessionLocal()
        record = db.query(CsfData).filter(CsfData.id == csf_data_id).first()
        db.close()
        return record

    @staticmethod
    async def get_by_document_id(document_id):
        db = SessionLocal()
        record = db.query(CsfData).filter(CsfData.document_id == document_id).first()
        db.close()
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
        db = SessionLocal()
        record = db.query(CsfData).filter(CsfData.id == csf_data_id).first()

        if record is None:
            db.close()
            return None

        if rfc is not None:
            record.rfc = rfc
        if curp is not None:
            record.curp = curp
        if nombre_o_razon_social is not None:
            record.nombre_o_razon_social = nombre_o_razon_social
        if regimen_fiscal is not None:
            record.regimen_fiscal = regimen_fiscal
        if codigo_postal is not None:
            record.codigo_postal = codigo_postal
        if fecha_inicio_operaciones is not None:
            record.fecha_inicio_operaciones = fecha_inicio_operaciones
        if estatus_padron is not None:
            record.estatus_padron = estatus_padron

        db.commit()
        db.refresh(record)
        db.close()

        return record

    @staticmethod
    async def delete_csf_data(csf_data_id):
        db = SessionLocal()
        record = db.query(CsfData).filter(CsfData.id == csf_data_id).first()

        if record is None:
            db.close()
            return None

        db.delete(record)
        db.commit()
        db.close()

        return True
