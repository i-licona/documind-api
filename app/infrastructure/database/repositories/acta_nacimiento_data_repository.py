from app.infrastructure.database.database import SessionLocal
from app.domain.models.database.acta_nacimiento_data import ActaNacimientoData


class ActaNacimientoDataRepository:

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
        db = SessionLocal()

        record = ActaNacimientoData(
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

        db.add(record)
        db.commit()
        db.refresh(record)
        db.close()

        return record

    @staticmethod
    async def get_all_acta_nacimiento_data():
        db = SessionLocal()
        records = db.query(ActaNacimientoData).all()
        db.close()
        return records

    @staticmethod
    async def get_by_id(acta_nacimiento_data_id):
        db = SessionLocal()
        record = db.query(ActaNacimientoData).filter(ActaNacimientoData.id == acta_nacimiento_data_id).first()
        db.close()
        return record

    @staticmethod
    async def get_by_document_id(document_id):
        db = SessionLocal()
        record = db.query(ActaNacimientoData).filter(ActaNacimientoData.document_id == document_id).first()
        db.close()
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
        db = SessionLocal()
        record = db.query(ActaNacimientoData).filter(ActaNacimientoData.id == acta_nacimiento_data_id).first()

        if record is None:
            db.close()
            return None

        if nombre_completo is not None:
            record.nombre_completo = nombre_completo
        if fecha_nacimiento is not None:
            record.fecha_nacimiento = fecha_nacimiento
        if lugar_nacimiento is not None:
            record.lugar_nacimiento = lugar_nacimiento
        if sexo is not None:
            record.sexo = sexo
        if nombre_padre is not None:
            record.nombre_padre = nombre_padre
        if nombre_madre is not None:
            record.nombre_madre = nombre_madre
        if numero_acta is not None:
            record.numero_acta = numero_acta
        if libro is not None:
            record.libro = libro
        if oficialia is not None:
            record.oficialia = oficialia
        if municipio_registro is not None:
            record.municipio_registro = municipio_registro
        if entidad_registro is not None:
            record.entidad_registro = entidad_registro
        if fecha_registro is not None:
            record.fecha_registro = fecha_registro

        db.commit()
        db.refresh(record)
        db.close()

        return record

    @staticmethod
    async def delete_acta_nacimiento_data(acta_nacimiento_data_id):
        db = SessionLocal()
        record = db.query(ActaNacimientoData).filter(ActaNacimientoData.id == acta_nacimiento_data_id).first()

        if record is None:
            db.close()
            return None

        db.delete(record)
        db.commit()
        db.close()

        return True
