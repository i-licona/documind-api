from uuid import UUID
from fastapi import APIRouter
from app.domain.models.dtos.create_customer_dto import CreateCustomerDto
from app.domain.models.dtos.update_customer_dto import UpdateCustomerDto
from app.domain.services.customer_service import CustomerService

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

@router.post("/create")
async def create_customer(request: CreateCustomerDto):
    return await CustomerService.create_customer(
        created_by=request.created_by,
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        status=request.status
    )

@router.get("/all")
async def get_all_customers():
    return await CustomerService.get_all_customers()

@router.get("/{customer_id}")
async def get_customer_by_id(customer_id: UUID):
    return await CustomerService.get_customer_by_id(customer_id)

@router.put("/{customer_id}")
async def update_customer(customer_id: UUID, request: UpdateCustomerDto):
    return await CustomerService.update_customer(
        customer_id=customer_id,
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        status=request.status
    )

@router.get("/{customer_id}/documents")
async def get_customer_documents(customer_id: UUID):
    return await CustomerService.get_customer_documents(customer_id)

@router.delete("/{customer_id}")
async def delete_customer(customer_id: UUID):
    return await CustomerService.delete_customer(customer_id)
