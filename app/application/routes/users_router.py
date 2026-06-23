from uuid import UUID

from fastapi import APIRouter

from app.domain.models.dtos.create_user_dto import CreateUserDto
from app.domain.models.dtos.update_user_dto import UpdateUserDto
from app.domain.services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/create")
async def create_user(
    request: CreateUserDto
):
    user = await UserService.save_user(
        email=request.email,
        password=request.password,
        full_name=request.full_name
    )
    return user

@router.get("/all")
async def get_all_users():
    users = await UserService.get_all_users()
    return users


@router.get("/{user_id}")
async def get_user_by_id(user_id: UUID):
    return await UserService.get_user_by_id(user_id)


@router.put("/{user_id}")
async def update_user(user_id: UUID, request: UpdateUserDto):
    return await UserService.update_user(
        user_id=user_id,
        email=request.email,
        password=request.password,
        full_name=request.full_name
    )


@router.delete("/{user_id}")
async def delete_user(user_id: UUID):
    return await UserService.delete_user(user_id)