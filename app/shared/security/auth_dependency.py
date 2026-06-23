from fastapi import Depends
from fastapi import HTTPException
from fastapi.security import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials

from jose import jwt
from jose.exceptions import JWTError

from app.shared.security.jwt_service import (
    SECRET_KEY,
    ALGORITHM
)

from app.infrastructure.database.repositories.user_repository import UserRepository


security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials
    print(f"Received token: {token}")  # Debugging statement
    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("iss")

        if not user_id:

            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        user_repository = UserRepository()

        user = await user_repository.get_by_id(user_id)

        if not user:

            raise HTTPException(
                status_code=401,
                detail="User not found"
            )

        return user

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )