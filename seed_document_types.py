from app.infrastructure.database.database import SessionLocal

from app.domain.models.database.document_type import DocumentType


db = SessionLocal()

document_types = [

    {
        "code": "user_ine",
        "name": "INE"
    },

    {
        "code": "user_curp",
        "name": "CURP"
    },

    {
        "code": "user_acta_nacimiento",
        "name": "Acta de nacimiento"
    },

    {
        "code": "user_csf",
        "name": "Constancia de situación fiscal"
    },
    {
        "code": "user_comprobante_domicilio",
        "name": "Comprobante de domicilio"
    },
    {
        "code": "user_pasaporte",
        "name": "Pasaporte"
    },
    {
        "code": "user_photo",
        "name": "Foto del usuario"
    }
]

for item in document_types:

    exists = db.query(DocumentType).filter(
        DocumentType.code == item["code"]
    ).first()

    if not exists:

        db.add(
            DocumentType(
                code=item["code"],
                name=item["name"]
            )
        )

db.commit()

print("Document types inserted")