from fastapi import APIRouter

from app.domain.models.dtos.login_request_dto import LoginRequest
from app.domain.services.auth_service import AuthService
from app.domain.services.chunk_service import ChunkService
router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/login")
async def login(
    request: LoginRequest
):

    result = await AuthService.login(
        email=request.email,
        password=request.password
    )

    return result