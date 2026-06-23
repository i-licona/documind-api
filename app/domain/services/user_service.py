from fastapi import HTTPException

from app.infrastructure.database.repositories.user_repository import UserRepository
from app.shared.security.password_hasher import PasswordHasher


class UserService:
    @staticmethod
    async def save_user(email: str, password: str, full_name: str):
        password_hash = PasswordHasher.hash_password(password)

        user_repository = UserRepository()
        user =await user_repository.create_user(
            full_name,
            email,
            password_hash
        )
        return user
    
    @staticmethod
    async def get_all_users():
        user_repository = UserRepository()
        users = await user_repository.get_all_users()
        return users

    @staticmethod
    async def get_user_by_id(user_id):
        user_repository = UserRepository()
        user = await user_repository.get_by_id(user_id)

        if user is None:
            raise HTTPException(status_code=404, detail="User not found")

        return user

    @staticmethod
    async def update_user(user_id, email: str | None = None, password: str | None = None,
                          full_name: str | None = None):
        user_repository = UserRepository()

        if email is not None:
            existing_user = await user_repository.get_user_by_email(email)
            if existing_user and existing_user.id != user_id:
                raise HTTPException(status_code=400, detail="Email already in use")

        password_hash = None
        if password is not None:
            password_hash = PasswordHasher.hash_password(password)

        user = await user_repository.update_user(
            user_id=user_id,
            email=email,
            password_hash=password_hash,
            full_name=full_name
        )

        if user is None:
            raise HTTPException(status_code=404, detail="User not found")

        return user

    @staticmethod
    async def delete_user(user_id):
        user_repository = UserRepository()
        user = await user_repository.get_by_id(user_id)

        if user is None:
            raise HTTPException(status_code=404, detail="User not found")

        return await user_repository.delete_user(user_id)