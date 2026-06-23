from app.infrastructure.database.database import SessionLocal
from app.domain.models.database.ine_data import IneData


class IneDataRepository:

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
        db = SessionLocal()

        ine_data = IneData(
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

        db.add(ine_data)
        db.commit()
        db.refresh(ine_data)
        db.close()

        return ine_data

    @staticmethod
    async def get_all_ine_data():
        db = SessionLocal()
        records = db.query(IneData).all()
        db.close()
        return records

    @staticmethod
    async def get_by_id(ine_data_id):
        db = SessionLocal()
        record = db.query(IneData).filter(IneData.id == ine_data_id).first()
        db.close()
        return record

    @staticmethod
    async def get_by_document_id(document_id):
        db = SessionLocal()
        record = db.query(IneData).filter(IneData.document_id == document_id).first()
        db.close()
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
        db = SessionLocal()
        record = db.query(IneData).filter(IneData.id == ine_data_id).first()

        if record is None:
            db.close()
            return None

        if nombre is not None:
            record.nombre = nombre
        if apellido_paterno is not None:
            record.apellido_paterno = apellido_paterno
        if apellido_materno is not None:
            record.apellido_materno = apellido_materno
        if curp is not None:
            record.curp = curp
        if sexo is not None:
            record.sexo = sexo
        if fecha_nacimiento is not None:
            record.fecha_nacimiento = fecha_nacimiento
        if clave_elector is not None:
            record.clave_elector = clave_elector
        if vigencia is not None:
            record.vigencia = vigencia
        if domicilio is not None:
            record.domicilio = domicilio
        if codigo_postal is not None:
            record.codigo_postal = codigo_postal
        if entidad is not None:
            record.entidad = entidad
        if municipio is not None:
            record.municipio = municipio

        db.commit()
        db.refresh(record)
        db.close()

        return record

    @staticmethod
    async def delete_ine_data(ine_data_id):
        db = SessionLocal()
        record = db.query(IneData).filter(IneData.id == ine_data_id).first()

        if record is None:
            db.close()
            return None

        db.delete(record)
        db.commit()
        db.close()

        return True
