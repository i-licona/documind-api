from app.infrastructure.database.database import SessionLocal
from app.domain.models.database.curp_data import CurpData


class CurpDataRepository:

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
        db = SessionLocal()

        curp_data = CurpData(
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

        db.add(curp_data)
        db.commit()
        db.refresh(curp_data)
        db.close()

        return curp_data

    @staticmethod
    async def get_all_curp_data():
        db = SessionLocal()
        records = db.query(CurpData).all()
        db.close()
        return records

    @staticmethod
    async def get_by_id(curp_data_id):
        db = SessionLocal()
        record = db.query(CurpData).filter(CurpData.id == curp_data_id).first()
        db.close()
        return record

    @staticmethod
    async def get_by_document_id(document_id):
        db = SessionLocal()
        record = db.query(CurpData).filter(CurpData.document_id == document_id).first()
        db.close()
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
        db = SessionLocal()
        record = db.query(CurpData).filter(CurpData.id == curp_data_id).first()

        if record is None:
            db.close()
            return None

        if curp is not None:
            record.curp = curp
        if nombres is not None:
            record.nombres = nombres
        if apellido_paterno is not None:
            record.apellido_paterno = apellido_paterno
        if apellido_materno is not None:
            record.apellido_materno = apellido_materno
        if sexo is not None:
            record.sexo = sexo
        if fecha_nacimiento is not None:
            record.fecha_nacimiento = fecha_nacimiento
        if entidad_nacimiento is not None:
            record.entidad_nacimiento = entidad_nacimiento
        if nacionalidad is not None:
            record.nacionalidad = nacionalidad

        db.commit()
        db.refresh(record)
        db.close()

        return record

    @staticmethod
    async def delete_curp_data(curp_data_id):
        db = SessionLocal()
        record = db.query(CurpData).filter(CurpData.id == curp_data_id).first()

        if record is None:
            db.close()
            return None

        db.delete(record)
        db.commit()
        db.close()

        return True
