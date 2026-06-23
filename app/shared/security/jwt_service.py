from datetime import datetime
from datetime import timedelta

from jose import jwt


SECRET_KEY = "DOCUMIND_API_SECRET_KEY"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60


class JwtService:

    @staticmethod
    def create_access_token(
        data: dict
    ):

        to_encode = data.copy()

        expire = (
            datetime.utcnow()
            + timedelta(
                minutes=ACCESS_TOKEN_EXPIRE_MINUTES
            )
        )

        to_encode.update({
            "exp": expire
        })

        encoded_jwt = jwt.encode(
            to_encode,
            SECRET_KEY,
            algorithm=ALGORITHM
        )

        return encoded_jwt