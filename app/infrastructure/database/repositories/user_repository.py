from app.infrastructure.database.database import SessionLocal
from app.domain.models.database.user import User


class UserRepository:

    @staticmethod
    async def create_user(
        name,
        email,
        password
    ):

        db = SessionLocal()

        user = User(
            full_name=name,
            email=email,
            password_hash=password
        )

        db.add(user)
        db.commit()
        db.refresh(user)
        db.close()
        return user

    @staticmethod
    async def get_all_users():
        db = SessionLocal()
        users = db.query(User).all()
        db.close()
        return users
    
    @staticmethod
    async def get_user_by_email(email: str):
        db = SessionLocal()
        user = db.query(User).filter(
            User.email == email
        ).first()
        db.close()
        return user
    
    @staticmethod
    async def get_by_id(user_id):
        db = SessionLocal()
        user = db.query(User).filter(
            User.id == user_id
        ).first()
        db.close()
        return user

    @staticmethod
    async def update_user(user_id, email=None, password_hash=None, full_name=None):
        db = SessionLocal()
        user = db.query(User).filter(
            User.id == user_id
        ).first()

        if user is None:
            db.close()
            return None

        if email is not None:
            user.email = email
        if full_name is not None:
            user.full_name = full_name
        if password_hash is not None:
            user.password_hash = password_hash

        db.commit()
        db.refresh(user)
        db.close()

        return user

    @staticmethod
    async def delete_user(user_id):
        db = SessionLocal()
        user = db.query(User).filter(
            User.id == user_id
        ).first()

        if user is None:
            db.close()
            return None

        db.delete(user)
        db.commit()
        db.close()

        return True