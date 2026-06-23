from app.shared.security.jwt_service import JwtService
from app.shared.exeptions.app_exception import AppException
from app.shared.security.password_hasher import PasswordHasher
from app.infrastructure.database.repositories.user_repository import UserRepository


class AuthService:

    @staticmethod
    async def login(
        email: str,
        password: str
    ):

        user_repository = UserRepository()

        user = await user_repository.get_user_by_email(email)

        if not user:

            raise AppException(
                type="invalid-credentials",
                title="Unauthorized",
                status=401,
                detail="Invalid email or password"
            )

        is_valid = PasswordHasher.verify_password(
            password,
            user.password_hash
        )

        if not is_valid:

            raise AppException(
                type="invalid-credentials",
                title="Unauthorized",
                status=401,
                detail="Invalid email or password"
            )

        token = JwtService.create_access_token({
            "iss": str(user.id),
            "email": user.email,
            "name": user.full_name
        })

        return { "access_token": token }