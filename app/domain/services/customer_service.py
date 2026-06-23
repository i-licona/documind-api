from fastapi import HTTPException
from app.infrastructure.database.repositories.customer_repository import CustomerRepository
from app.infrastructure.database.repositories.document_repository import DocumentRepository
from app.infrastructure.database.repositories.document_type_repository import DocumentTypeRepository
from app.infrastructure.database.repositories.ine_data_repository import IneDataRepository
from app.infrastructure.database.repositories.curp_data_repository import CurpDataRepository
from app.infrastructure.database.repositories.acta_nacimiento_data_repository import ActaNacimientoDataRepository
from app.infrastructure.database.repositories.csf_data_repository import CsfDataRepository


class CustomerService:

    @staticmethod
    async def create_customer(created_by, full_name, email=None, phone=None, status="ACTIVE"):
        if email is not None:
            existing_customer = await CustomerRepository.get_by_email(email)
            if existing_customer:
                raise HTTPException(status_code=400, detail="Customer email already exists")

        return await CustomerRepository.create_customer(
            created_by=created_by,
            full_name=full_name,
            email=email,
            phone=phone,
            status=status
        )

    @staticmethod
    async def get_all_customers():
        return await CustomerRepository.get_all_customers()

    @staticmethod
    async def get_customer_by_id(customer_id):
        customer = await CustomerRepository.get_by_id(customer_id)
        if customer is None:
            raise HTTPException(status_code=404, detail="Customer not found")
        return customer

    @staticmethod
    async def update_customer(customer_id, full_name=None, email=None, phone=None, status=None):
        if email is not None:
            existing_customer = await CustomerRepository.get_by_email(email)
            if existing_customer and existing_customer.id != customer_id:
                raise HTTPException(status_code=400, detail="Customer email already exists")

        customer = await CustomerRepository.update_customer(
            customer_id=customer_id,
            full_name=full_name,
            email=email,
            phone=phone,
            status=status
        )

        if customer is None:
            raise HTTPException(status_code=404, detail="Customer not found")

        return customer

    @staticmethod
    async def delete_customer(customer_id):
        customer = await CustomerRepository.get_by_id(customer_id)
        if customer is None:
            raise HTTPException(status_code=404, detail="Customer not found")
        return await CustomerRepository.delete_customer(customer_id)

    @staticmethod
    async def get_customer_documents(customer_id):
        customer = await CustomerRepository.get_by_id(customer_id)
        if customer is None:
            raise HTTPException(status_code=404, detail="Customer not found")

        documents = DocumentRepository.get_documents_by_customer_id(customer_id)

        type_cache = {}
        result = []

        for document in documents:
            document_type = type_cache.get(document.document_type_id)
            if document_type is None:
                document_type = await DocumentTypeRepository.get_by_id(document.document_type_id)
                type_cache[document.document_type_id] = document_type

            specific_data = None
            code = document_type.code.upper() if document_type is not None and document_type.code else None

            if code == "INE":
                specific_data = await IneDataRepository.get_by_document_id(document.id)
            elif code == "CURP":
                specific_data = await CurpDataRepository.get_by_document_id(document.id)
            elif code in {"ACTA_NACIMIENTO", "ACTA-NACIMIENTO", "BIRTH_CERTIFICATE"}:
                specific_data = await ActaNacimientoDataRepository.get_by_document_id(document.id)
            elif code == "CSF":
                specific_data = await CsfDataRepository.get_by_document_id(document.id)

            result.append({
                "document": document,
                "document_type": {
                    "id": document_type.id if document_type is not None else None,
                    "code": document_type.code if document_type is not None else None,
                    "name": document_type.name if document_type is not None else None
                },
                "specific_data": specific_data
            })

        return result
